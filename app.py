import streamlit as st
import json
import os
import asyncio
import base64
import time
import tempfile
import requests
import edge_tts
from groq import Groq
from streamlit_mic_recorder import mic_recorder

from estilos import inyectar_estilos
from base_conocimiento import CORPUS_SEMIOLOGICO_Y_LEGAL, DICCIONARIO_FENOMENOLOGICO
from casos_clinicos import CASOS_CLINICOS
from generador_hsi import generar_pdf_hsi

st.set_page_config(
    page_title="Simulador Clínico EPA | Residencias Salud Mental Mendoza",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------------------------------------------------------------
# INICIALIZACIÓN DE CLIENTES Y ESTADO
# -------------------------------------------------------------------------
def obtener_cliente_groq():
    api_key = st.secrets.get("GROQ_API_KEY", os.environ.get("GROQ_API_KEY", ""))
    if not api_key:
        return None
    return Groq(api_key=api_key)

def inicializar_estado():
    defaults = {
        "caso_id": "caso_1",
        "historial": [],
        "alianza": 50,
        "reticencia": 45,
        "estado_emocional": "neutral",
        "pista_socratica": "",
        "notas_equipo": "",
        "auditoria_resultado": None,
        "inicio_tiempo": time.time(),
        "modo_proyector": False,
        "ultimo_audio_b64": None,
        "ultimo_hash_audio": ""
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

inicializar_estado()
inyectar_estilos(st.session_state.modo_proyector)

# -------------------------------------------------------------------------
# MOTOR ACÚSTICO: OÍDO WHISPER + VOZ NEURONAL HUMANA (ELEVENLABS / EDGE-TTS)
# -------------------------------------------------------------------------
def transcribir_audio_clinico(audio_bytes: bytes) -> str:
    cliente = obtener_cliente_groq()
    if not cliente:
        st.error("Falta configurar GROQ_API_KEY en los Secrets de Streamlit.")
        return ""
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
            tmp.write(audio_bytes)
            tmp_path = tmp.name

        prompt_medico = (
            "Entrevista clínica de psiquiatría, psicología y trabajo social en Mendoza, Argentina. "
            "Términos frecuentes: EPA, estado psíquico actual, sensopercepción, alucinaciones, pseudoalucinaciones, "
            "taquipsiquia, bradipsiquia, interceptación del pensamiento, eutimia, hipotimia, hipertimia, "
            "clinofilia, paraprosexia, insight, juicio de realidad, Ley 26.657, Ley 8.597, Hospital Pereyra, "
            "El Sauce, Godoy Cruz, Guaymallén, voseo mendocino."
        )
        with open(tmp_path, "rb") as f:
            transcripcion = cliente.audio.transcriptions.create(
                file=(tmp_path, f.read()),
                model="whisper-large-v3",
                language="es",
                prompt=prompt_medico,
                temperature=0.0
            )
        os.remove(tmp_path)
        return transcripcion.text.strip()
    except Exception as e:
        st.warning(f"No se pudo procesar el audio: {e}")
        return ""


def sintetizar_voz_humana(texto: str, caso: dict, estado_emocional: str) -> str:
    """Genera audio en base64 usando ElevenLabs (primario) o Edge-TTS Neuronal con prosodia adaptativa (respaldo)."""
    if not texto:
        return ""

    eleven_key = st.secrets.get("ELEVENLABS_API_KEY", os.environ.get("ELEVENLABS_API_KEY", ""))
    prosodia = caso.get("prosodia_base", {"rate": "+0%", "pitch": "+0Hz", "stability": 0.5, "style": 0.5})

    # Ajuste dinámico según emoción del turno
    estabilidad = prosodia.get("stability", 0.5)
    estilo = prosodia.get("style", 0.5)
    rate = prosodia.get("rate", "+0%")
    pitch = prosodia.get("pitch", "+0Hz")

    if estado_emocional in ["suspicaz", "tenso", "irritable", "desafiante"]:
        estabilidad = max(0.25, estabilidad - 0.15)
        estilo = min(0.95, estilo + 0.2)
    elif estado_emocional in ["melancolico", "apagado", "perplejo"]:
        estabilidad = min(0.80, estabilidad + 0.12)

    # Intento 1: ElevenLabs API (Multilingual v2)
    if eleven_key:
        try:
            voice_id = caso.get("voz_elevenlabs_id", "ErXwobaYiN019PkySvjV")
            url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
            headers = {
                "Accept": "audio/mpeg",
                "Content-Type": "application/json",
                "xi-api-key": eleven_key
            }
            payload = {
                "text": texto,
                "model_id": "eleven_multilingual_v2",
                "voice_settings": {
                    "stability": estabilidad,
                    "similarity_boost": 0.78,
                    "style": estilo,
                    "use_speaker_boost": True
                }
            }
            resp = requests.post(url, json=payload, headers=headers, timeout=12)
            if resp.status_code == 200:
                return base64.b64encode(resp.content).decode("utf-8")
        except Exception:
            pass

    # Intento 2: Edge-TTS Neuronal (Respaldo automático gratuito de alta calidad)
    try:
        voz_edge = caso.get("voz_edge", "es-AR-TomasNeural")
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp_mp3:
            mp3_path = tmp_mp3.name

        async def _generar_edge():
            communicate = edge_tts.Communicate(texto, voz_edge, rate=rate, pitch=pitch)
            await communicate.save(mp3_path)

        asyncio.run(_generar_edge())
        with open(mp3_path, "rb") as f:
            audio_b64 = base64.b64encode(f.read()).decode("utf-8")
        os.remove(mp3_path)
        return audio_b64
    except Exception:
        return ""


def reproducir_audio_html(audio_b64: str, autoplay: bool = True):
    if not audio_b64:
        return
    auto_attr = "autoplay" if autoplay else ""
    html_audio = f"""
    <audio controls {auto_attr} style="width: 100%; height: 34px; margin-top: 8px; border-radius: 8px;">
        <source src="data:audio/mp3;base64,{audio_b64}" type="audio/mp3">
    </audio>
    """
    st.markdown(html_audio, unsafe_allow_html=True)

# -------------------------------------------------------------------------
# MOTORES DE IA CLÍNICA: PACIENTE, SUPERVISOR SOCRÁTICO Y AUDITOR TRIPLE CAPA
# -------------------------------------------------------------------------
def generar_respuesta_paciente(pregunta_equipo: str, caso: dict):
    cliente = obtener_cliente_groq()
    if not cliente:
        st.error("Configurá GROQ_API_KEY en Secrets para iniciar.")
        return

    mensajes = [
        {
            "role": "system",
            "content": (
                f"{caso['prompt_paciente']}\n\n"
                f"ESTADO ACTUAL DEL VÍNCULO: Alianza={st.session_state.alianza}/100, "
                f"Reticencia={st.session_state.reticencia}/100. "
                "Respondé ÚNICAMENTE con un objeto JSON válido sin bloques markdown adicionales."
            )
        }
    ]
    for turno in st.session_state.historial:
        mensajes.append({"role": "user", "content": turno["equipo"]})
        mensajes.append({
            "role": "assistant",
            "content": json.dumps({
                "observacion_conductual": turno["observacion"],
                "respuesta_verbal": turno["paciente"],
                "estado_emocional": turno["emocion"],
                "delta_alianza": 0,
                "delta_reticencia": 0
            }, ensure_ascii=False)
        })

    mensajes.append({"role": "user", "content": pregunta_equipo})

    try:
        comp = cliente.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=mensajes,
            temperature=0.65,
            max_tokens=500,
            response_format={"type": "json_object"}
        )
        raw = comp.choices[0].message.content
        data = json.loads(raw)

        obs = data.get("observacion_conductual", "Mantiene la mirada fija en el escritorio y aguarda en silencio.")
        resp = data.get("respuesta_verbal", "...")
        emocion = data.get("estado_emocional", "neutral")
        d_ali = int(data.get("delta_alianza", 0))
        d_ret = int(data.get("delta_reticencia", 0))

        st.session_state.alianza = max(0, min(100, st.session_state.alianza + d_ali))
        st.session_state.reticencia = max(0, min(100, st.session_state.reticencia + d_ret))
        st.session_state.estado_emocional = emocion

        audio_b64 = sintetizar_voz_humana(resp, caso, emocion)

        st.session_state.historial.append({
            "equipo": pregunta_equipo,
            "observacion": obs,
            "paciente": resp,
            "emocion": emocion,
            "audio_b64": audio_b64
        })
        st.session_state.pista_socratica = ""
    except Exception as e:
        st.error(f"Error en el motor clínico: {e}")


def generar_pista_socratica(caso: dict) -> str:
    cliente = obtener_cliente_groq()
    if not cliente:
        return "Verificá la configuración de GROQ_API_KEY."

    resumen_chat = "\n".join([
        f"Equipo: {t['equipo']} | Obs: {t['observacion']} | Paciente: {t['paciente']}"
        for t in st.session_state.historial[-6:]
    ])
    prompt = f"""
    Sos un Jefe de Residentes y Supervisor Clínico Socrático en Mendoza.
    El equipo está entrevistando a este caso: {caso['titulo']} ({caso['contexto_sala']}).
    Últimos intercambios:
    {resumen_chat if resumen_chat else 'La entrevista recién comienza.'}

    Alianza actual: {st.session_state.alianza}/100 | Reticencia: {st.session_state.reticencia}/100.
    Tu tarea: Dar UNA pista pedagógica socrática breve (máximo 4 líneas) para orientar al equipo de residentes (psiquiatría, psicología, trabajo social) SIN revelar el diagnóstico ni dar la respuesta servida. Usá una pregunta disparadora o señalá un signo conductual/semiológico que dejaron pasar, apoyándote en la semiología clásica (Pereyra, Vallejo, Betta) o en la exploración interdisciplinaria.
    """
    comp = cliente.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.5,
        max_tokens=220
    )
    return comp.choices[0].message.content.strip()


def auditar_ateneo_completo(caso: dict, datos_residentes: dict) -> dict:
    cliente = obtener_cliente_groq()
    if not cliente:
        return {}

    transcripcion_completa = "\n".join([
        f"Turno {i+1} - Equipo: {t['equipo']}\n   [Conducta]: {t['observacion']}\n   [Paciente]: {t['paciente']}"
        for i, t in enumerate(st.session_state.historial)
    ])

    prompt_auditor = f"""
    Actuá como un Tribunal Académico de Residencias de Salud Mental de Mendoza (Psiquiatría, Psicología y Trabajo Social).
    Evaluá con máximo rigor científico, fenomenológico y legal el desempeño del equipo en este caso.

    === CORPUS BIBLIOGRÁFICO Y LEGAL OBLIGATORIO ===
    {CORPUS_SEMIOLOGICO_Y_LEGAL}

    === CASO CLÍNICO Y FORMULACIÓN DE REFERENCIA ===
    Caso: {caso['titulo']}
    Esferas Modelo: {json.dumps(caso['esferas_modelo'], ensure_ascii=False)}
    Conducta Legal Modelo: {caso['conducta_legal_modelo']}

    === ENTREVISTA REALIZADA EN VIVO ===
    {transcripcion_completa if transcripcion_completa else 'No se registraron preguntas previas.'}
    Alianza final: {st.session_state.alianza}/100 | Reticencia final: {st.session_state.reticencia}/100.

    === PRODUCCIÓN ESCRITA POR LOS RESIDENTES ===
    Motivo de consulta: {datos_residentes['motivo_consulta']}
    Enfermedad actual: {datos_residentes['enfermedad_actual']}
    EPA redactado: {json.dumps(datos_residentes['epa'], ensure_ascii=False)}
    Conducta legal e interdisciplinaria propuesta: {datos_residentes['conducta_legal']}

    INSTRUCCIONES DE EVALUACIÓN:
    Devolvé ÚNICAMENTE un JSON válido con estas claves exactas:
    {{
      "puntaje_total": entero 0-100,
      "ejes": {{
        "Rigor Semiologico (30%)": entero 0-100,
        "Tecnica de Entrevista y Alianza (25%)": entero 0-100,
        "Exploracion de Riesgo y Seguridad (20%)": entero 0-100,
        "Encuadre Medico-Legal Ley 26.657 (15%)": entero 0-100,
        "Mirada Interdisciplinaria (10%)": entero 0-100
      }},
      "capa_semiologica": "Análisis detallado esfera por esfera comparando citas textuales del paciente con lo escrito por los residentes, citando a Pereyra, Vallejo Ruiloba, Betta, Capponi o Schneider.",
      "capa_neurobiologica": "Explicación fisiopatológica/neurobiológica del cuadro y diagnósticos diferenciales orgánicos/tóxicos exigibles.",
      "capa_legal": "Dictamen estricto sobre riesgo cierto e inminente (Art. 20 Ley 26.657 / Dec. 603/13), Ley Provincial 8.597 de Mendoza y articulación entre Psiquiatría, Psicología y Trabajo Social.",
      "analisis_entrevista": "Identificación de momentos bisagra (aciertos, oportunidades perdidas y posibles sesgos cognitivos como anclaje prematuro o confrontación).",
      "bibliografia": "Lista formal de referencias bibliográficas y normativas aplicadas en la corrección."
    }}
    """
    comp = cliente.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt_auditor}],
        temperature=0.35,
        max_tokens=2200,
        response_format={"type": "json_object"}
    )
    return json.loads(comp.choices[0].message.content)

# -------------------------------------------------------------------------
# CABECERA Y BARRA DE CONTROL SUPERIOR
# -------------------------------------------------------------------------
st.markdown("""
<div class="clinical-header">
    <h1>Simulador Clínico Interdisciplinario · Examen del Estado Psíquico Actual (EPA)</h1>
    <p>Entrenamiento en Semiología Fenomenológica, Razonamiento Diagnóstico y Marco Legal (Ley 26.657 · Ley 8.597 Mendoza)</p>
</div>
""", unsafe_allow_html=True)

col_sel, col_proy, col_reset = st.columns([5, 2, 2])
with col_sel:
    opciones_casos = {k: v["titulo"] for k, v in CASOS_CLINICOS.items()}
    nuevo_caso = st.selectbox(
        "Seleccionar Caso Clínico del Ateneo:",
        options=list(opciones_casos.keys()),
        format_func=lambda x: opciones_casos[x],
        index=list(opciones_casos.keys()).index(st.session_state.caso_id)
    )
    if nuevo_caso != st.session_state.caso_id:
        st.session_state.caso_id = nuevo_caso
        st.session_state.historial = []
        st.session_state.alianza = 50
        st.session_state.reticencia = 45
        st.session_state.estado_emocional = "neutral"
        st.session_state.pista_socratica = ""
        st.session_state.auditoria_resultado = None
        st.session_state.inicio_tiempo = time.time()
        st.rerun()

with col_proy:
    st.write("")
    st.session_state.modo_proyector = st.toggle("Modo Auditorio / Proyector", value=st.session_state.modo_proyector)

with col_reset:
    st.write("")
    if st.button("Reiniciar Entrevista", use_container_width=True):
        st.session_state.historial = []
        st.session_state.alianza = 50
        st.session_state.reticencia = 45
        st.session_state.estado_emocional = "neutral"
        st.session_state.pista_socratica = ""
        st.session_state.auditoria_resultado = None
        st.session_state.inicio_tiempo = time.time()
        st.rerun()

caso_actual = CASOS_CLINICOS[st.session_state.caso_id]

# -------------------------------------------------------------------------
# NAVEGACIÓN PRINCIPAL POR PESTAÑAS CLÍNICAS
# -------------------------------------------------------------------------
tab_consultorio, tab_epa, tab_glosario = st.tabs([
    "1. Consultorio Interactivo (Entrevista en Vivo)",
    "2. Redacción HSI, Auditoría y Descarga PDF",
    "3. Matriz Fenomenológica y Marco Legal (Consulta Rápida)"
])

# =========================================================================
# PESTAÑA 1: CONSULTORIO INTERACTIVO
# =========================================================================
with tab_consultorio:
    st.info(f"**Contexto de Ingreso:** {caso_actual['contexto_sala']}  \n**Filiación:** {caso_actual['datos_filiatorios']}")

    col_chat, col_panel = st.columns([7, 3], gap="large")

    with col_chat:
        if not st.session_state.historial:
            st.markdown("""
            <div class="paciente-card">
                <span class="tag-prosodia">Paciente en sala · Esperando primera intervención</span>
                <div class="observacion-conductual">El paciente toma asiento frente al equipo interdisciplinario. Observa el entorno con cautela mientras aguarda que inicien la entrevista.</div>
                <p class="discurso-paciente">«Buenas... ¿ustedes son los que me van a atender hoy?»</p>
            </div>
            """, unsafe_allow_html=True)

        for idx, turno in enumerate(st.session_state.historial):
            st.markdown(f"""
            <div class="equipo-card">
                <div class="equipo-label">Equipo Interdisciplinario · Turno {idx + 1}</div>
                <p class="equipo-texto">{turno['equipo']}</p>
            </div>
            """, unsafe_allow_html=True)

            es_ultimo = (idx == len(st.session_state.historial) - 1)
            st.markdown(f"""
            <div class="paciente-card">
                <span class="tag-prosodia">Prosodia / Estado afectivo: {turno['emocion']}</span>
                <div class="observacion-conductual">{turno['observacion']}</div>
                <p class="discurso-paciente">«{turno['paciente']}»</p>
            </div>
            """, unsafe_allow_html=True)

            if turno.get("audio_b64"):
                reproducir_audio_html(turno["audio_b64"], autoplay=es_ultimo)

        st.markdown("---")
        st.markdown("##### Intervenir en la Entrevista (Voz o Texto)")
        c_mic, c_txt = st.columns([2, 6])

        with c_mic:
            audio_grabado = mic_recorder(
                start_prompt="Hablar por Micrófono",
                stop_prompt="Detener y Enviar",
                just_once=True,
                use_container_width=True,
                key=f"mic_{len(st.session_state.historial)}"
            )

        if audio_grabado and audio_grabado.get("bytes"):
            with st.spinner("Procesando voz clínica con Whisper Large-v3..."):
                texto_voz = transcribir_audio_clinico(audio_grabado["bytes"])
            if texto_voz:
                with st.spinner("El paciente está respondiendo..."):
                    generar_respuesta_paciente(texto_voz, caso_actual)
                st.rerun()

        with c_txt:
            with st.form(key=f"form_chat_{len(st.session_state.historial)}", clear_on_submit=True):
                pregunta_txt = st.text_input(
                    "Escribí la pregunta o intervención del equipo:",
                    placeholder="Ej.: Contame un poco qué te trajo hoy hasta acá y cómo venís durmiendo...",
                    label_visibility="collapsed"
                )
                enviar_txt = st.form_submit_button("Enviar Intervención al Paciente", use_container_width=True)
                if enviar_txt and pregunta_txt.strip():
                    with st.spinner("El paciente está elaborando su respuesta..."):
                        generar_respuesta_paciente(pregunta_txt.strip(), caso_actual)
                    st.rerun()

    with col_panel:
        st.markdown('<div class="panel-caja">', unsafe_allow_html=True)
        st.markdown("#### Termómetro Vincular")
        minutos = int((time.time() - st.session_state.inicio_tiempo) // 60)
        st.markdown(f"""
        <div class="metric-pill">
            <div class="metric-title">Tiempo de Entrevista / Turnos</div>
            <div class="metric-val">{minutos} min · {len(st.session_state.historial)} turnos</div>
        </div>
        """, unsafe_allow_html=True)

        st.caption(f"Alianza Terapéutica: **{st.session_state.alianza}%**")
        st.progress(st.session_state.alianza / 100)

        st.caption(f"Reticencia / Defensa: **{st.session_state.reticencia}%**")
        st.progress(st.session_state.reticencia / 100)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="panel-caja">', unsafe_allow_html=True)
        st.markdown("#### Supervisor Socrático")
        st.caption("Orientación pedagógica en vivo sin revelar el diagnóstico.")
        if st.button("Solicitar Pista de Supervisión", use_container_width=True):
            with st.spinner("Analizando dinámica de entrevista..."):
                st.session_state.pista_socratica = generar_pista_socratica(caso_actual)
        if st.session_state.pista_socratica:
            st.markdown(f'<div class="caja-socratica">{st.session_state.pista_socratica}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="panel-caja">', unsafe_allow_html=True)
        st.markdown("#### Libreta de Hallazgos")
        st.session_state.notas_equipo = st.text_area(
            "Anotaciones rápidas durante la entrevista:",
            value=st.session_state.notas_equipo,
            height=170,
            placeholder="Anotá citas textuales, signos observados o preguntas pendientes para Trabajo Social / Psicología..."
        )
        st.markdown('</div>', unsafe_allow_html=True)

# =========================================================================
# PESTAÑA 2: ARMADO DEL EPA, AUDITORÍA Y GENERACIÓN DE PDF HSI
# =========================================================================
with tab_epa:
    st.markdown("### Construcción Colectiva de Historia de Salud Integrada (HSI)")
    st.caption("Completen cada esfera semiológica con precisión técnica antes de ejecutar la auditoría académica.")

    col_mc, col_ea = st.columns(2)
    with col_mc:
        motivo_consulta = st.text_area(
            "Motivo de Consulta (Texto entrecomillado del paciente + motivo técnico):",
            height=100,
            placeholder='Ej.: "Me cortan los pensamientos desde el tablero". Cuadro de insomnio e ideación persecutoria de 72 hs de evolución.'
        )
    with col_ea:
        enfermedad_actual = st.text_area(
            "Antecedentes de la Enfermedad Actual (Cronología, desencadenantes, red):",
            height=100,
            placeholder="Describir inicio, evolución longitudinal, impacto funcional, consumo de sustancias y red de apoyo en Mendoza..."
        )

    st.markdown("#### Examen del Estado Psíquico Actual (12 Esferas Clásicas)")
    esferas_lista = list(caso_actual["esferas_modelo"].keys())
    epa_inputs = {}

    col_e1, col_e2 = st.columns(2)
    for i, esfera in enumerate(esferas_lista):
        destino = col_e1 if i < 6 else col_e2
        with destino:
            epa_inputs[esfera] = st.text_input(
                esfera,
                key=f"input_{st.session_state.caso_id}_{i}",
                placeholder="Consignar hallazgos semiológicos precisos..."
            )

    conducta_legal = st.text_area(
        "Evaluación de Riesgo Cierto e Inminente y Conducta Interdisciplinaria (Ley 26.657 / Ley 8.597 Mendoza):",
        height=120,
        placeholder="Fundamentar si existe o no riesgo cierto e inminente (Art. 20), modalidad de abordaje (ambulatorio vs. internación), descartes orgánicos y articulación entre Psiquiatría, Psicología y Trabajo Social..."
    )

    if st.button("Auditar EPA y Generar Dictamen Académico + PDF HSI", type="primary", use_container_width=True):
        datos_res = {
            "motivo_consulta": motivo_consulta,
            "enfermedad_actual": enfermedad_actual,
            "epa": epa_inputs,
            "conducta_legal": conducta_legal
        }
        with st.spinner("Ejecutando auditoría semiológica, neurobiológica y legal de triple capa..."):
            resultado = auditar_ateneo_completo(caso_actual, datos_res)
            if resultado:
                st.session_state.auditoria_resultado = resultado
                st.session_state.ultimo_datos_res = datos_res

    if st.session_state.auditoria_resultado:
        aud = st.session_state.auditoria_resultado
        st.markdown("---")
        st.markdown(f"## Resultado de Auditoría Académica · Índice Global: `{aud.get('puntaje_total', 0)} / 100`")

        cols_ejes = st.columns(5)
        for idx_e, (nombre_eje, puntaje_eje) in enumerate(aud.get("ejes", {}).items()):
            with cols_ejes[idx_e]:
                st.metric(label=nombre_eje, value=f"{puntaje_eje}%")

        st.markdown("#### Capa 1 · Precisión Semiológica y Traducción Fenomenológica")
        st.write(aud.get("capa_semiologica", ""))

        st.markdown("#### Capa 2 · Correlato Neurobiológico y Diagnóstico Diferencial")
        st.write(aud.get("capa_neurobiologica", ""))

        st.markdown("#### Capa 3 · Dictamen Jurídico-Institucional e Interdisciplinario (Mendoza)")
        st.write(aud.get("capa_legal", ""))

        st.markdown("#### Análisis de Dinámica de Entrevista y Sesgos Cognitivos")
        st.write(aud.get("analisis_entrevista", ""))

        with st.expander("Ver Respaldo Bibliográfico Citado"):
            st.write(aud.get("bibliografia", ""))

        # Generación de texto plano HSI listo para copiar
        texto_hsi_plano = (
            f"MOTIVO DE CONSULTA:\n{st.session_state.ultimo_datos_res['motivo_consulta']}\n\n"
            f"ENFERMEDAD ACTUAL:\n{st.session_state.ultimo_datos_res['enfermedad_actual']}\n\n"
            f"EXAMEN DEL ESTADO PSÍQUICO ACTUAL (EPA):\n" +
            "\n".join([f"- {k}: {v}" for k, v in st.session_state.ultimo_datos_res["epa"].items()]) +
            f"\n\nEVALUACIÓN DE RIESGO Y CONDUCTA INTERDISCIPLINARIA (LEY 26.657 / LEY 8.597):\n"
            f"{st.session_state.ultimo_datos_res['conducta_legal']}"
        )
        with st.expander("Texto Plano Listo para Pegar en HSI"):
            st.code(texto_hsi_plano, language="text")

        pdf_bytes = generar_pdf_hsi(caso_actual, st.session_state.ultimo_datos_res, aud)
        st.download_button(
            label="Descargar Historia Clínica HSI + Informe de Auditoría (PDF Editorial)",
            data=pdf_bytes,
            file_name=f"HSI_EPA_{st.session_state.caso_id}.pdf",
            mime="application/pdf",
            use_container_width=True
        )

# =========================================================================
# PESTAÑA 3: DICCIONARIO FENOMENOLÓGICO Y MARCO LEGAL
# =========================================================================
with tab_glosario:
    st.markdown("### Matriz Comparativa de Criterios Semiológicos y Marco Legal")
    st.caption("Referencia rápida para el auditorio basada en Pereyra, Vallejo Ruiloba, Betta, Jaspers y Ley 26.657.")

    for item in DICCIONARIO_FENOMENOLOGICO:
        with st.expander(f"{item['termino']} — ({item['autores']})"):
            st.write(item["explicacion"])
            st.info(f"**Analogía clínica:** {item['analogia']}")
