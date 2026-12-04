import streamlit as st
import json
import os
import asyncio
import base64
import time
import tempfile
import hashlib
from concurrent.futures import ThreadPoolExecutor
import requests
import edge_tts
from groq import Groq

from base_conocimiento import (
    CORPUS_ACADEMICO_Y_LEGAL,
    MODULO_PEDAGOGICO_GUIA,
    ENTREVISTAS_EJEMPLO_COMENTADAS
)
from casos_clinicos import CASOS_CLINICOS
from generador_hsi import generar_pdf_hsi

st.set_page_config(
    page_title="Simulador Clínico EPA | Residencias Salud Mental Mendoza",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# -------------------------------------------------------------------------
# ESTILOS EDITORIALES MÉDICOS
# -------------------------------------------------------------------------
def aplicar_estilos(modo_proyector: bool):
    escala = "1.16" if modo_proyector else "1.0"
    fuente_chat = "1.2rem" if modo_proyector else "1.03rem"
    st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Source+Serif+4:ital,wght@0,400;0,600;1,400&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Inter', sans-serif;
        background-color: #F8FAFC;
        color: #0F172A;
        font-size: calc(16px * {escala});
    }}
    #MainMenu, footer, header {{visibility: hidden;}}
    .block-container {{
        padding-top: 1.2rem !important;
        padding-bottom: 3rem !important;
        max-width: 1400px !important;
    }}
    .clinical-header {{
        background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);
        color: #FFFFFF;
        padding: 1.3rem 1.8rem;
        border-radius: 14px;
        margin-bottom: 1.2rem;
        border-left: 6px solid #0D9488;
        box-shadow: 0 4px 18px rgba(15, 23, 42, 0.08);
    }}
    .clinical-header h1 {{
        font-size: 1.4rem;
        font-weight: 700;
        margin: 0 0 0.25rem 0;
        color: #F8FAFC;
    }}
    .clinical-header p {{
        margin: 0;
        font-size: 0.9rem;
        color: #CBD5E1;
    }}
    .paciente-card {{
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-left: 4px solid #0D9488;
        border-radius: 12px;
        padding: 1.05rem 1.3rem;
        margin-bottom: 0.9rem;
        box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
    }}
    .observacion-conductual {{
        background-color: #FEFCE8;
        border: 1px solid #FEF08A;
        border-radius: 8px;
        padding: 0.5rem 0.8rem;
        margin-bottom: 0.7rem;
        font-style: italic;
        font-size: 0.88rem;
        color: #713F12;
    }}
    .discurso-paciente {{
        font-family: 'Source Serif 4', Georgia, serif;
        font-size: {fuente_chat};
        line-height: 1.6;
        color: #0F172A;
        margin: 0;
    }}
    .tag-prosodia {{
        display: inline-block;
        font-size: 0.74rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        color: #0F766E;
        background-color: #CCFBF1;
        padding: 0.16rem 0.58rem;
        border-radius: 999px;
        margin-bottom: 0.5rem;
    }}
    .equipo-card {{
        background-color: #EFF6FF;
        border: 1px solid #BFDBFE;
        border-right: 4px solid #1D4ED8;
        border-radius: 12px;
        padding: 0.9rem 1.2rem;
        margin-bottom: 0.9rem;
        margin-left: 3rem;
    }}
    .equipo-label {{
        font-size: 0.75rem;
        font-weight: 700;
        text-transform: uppercase;
        color: #1E40AF;
        margin-bottom: 0.25rem;
    }}
    .equipo-texto {{
        font-size: 0.96rem;
        color: #1E293B;
        margin: 0;
    }}
    .panel-caja {{
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 1.1rem;
        margin-bottom: 0.9rem;
    }}
    .caja-socratica {{
        background-color: #FFFBEB;
        border: 1px solid #FCD34D;
        border-left: 4px solid #D97706;
        border-radius: 10px;
        padding: 0.95rem 1.1rem;
        margin-top: 0.7rem;
        font-size: 0.9rem;
        color: #78350F;
    }}
    </style>
    """, unsafe_allow_html=True)

# -------------------------------------------------------------------------
# ESTADO Y CLIENTES
# -------------------------------------------------------------------------
def obtener_groq():
    key = ""
    try:
        key = st.secrets.get("GROQ_API_KEY", "")
    except Exception:
        pass
    if not key:
        key = os.environ.get("GROQ_API_KEY", "")
    return Groq(api_key=key) if key else None

def init_state():
    if "casos_disponibles" not in st.session_state:
        st.session_state.casos_disponibles = dict(CASOS_CLINICOS)
    defaults = {
        "caso_id": "caso_1",
        "historial": [],
        "alianza": 50,
        "reticencia": 45,
        "estado_emocional": "neutral",
        "pista_socratica": "",
        "notas_equipo": "",
        "auditoria_resultado": None,
        "ultimo_datos_res": None,
        "inicio_tiempo": time.time(),
        "modo_proyector": False,
        "hash_audio_procesado": "",
        "feedback_traduccion": ""
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()
aplicar_estilos(st.session_state.modo_proyector)

# -------------------------------------------------------------------------
# MOTOR ACÚSTICO BLINDADO (OÍDO WHISPER + VOZ ELEVENLABS / EDGE-TTS EN HILO)
# -------------------------------------------------------------------------
def transcribir_audio(audio_bytes: bytes) -> str:
    cliente = obtener_groq()
    if not cliente:
        st.error("Falta configurar GROQ_API_KEY en los Secrets de Streamlit.")
        return ""
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
            tmp.write(audio_bytes)
            tmp_path = tmp.name

        prompt_clinico = (
            "Entrevista clínica de psiquiatría, psicología y trabajo social en Mendoza, Argentina. "
            "Términos: EPA, sensopercepción, alucinaciones, pseudoalucinaciones, taquipsiquia, bradipsiquia, "
            "interceptación del pensamiento, eutimia, hipotimia, hipertimia, clinofilia, paraprosexia, insight, "
            "juicio de realidad, Ley 26.657, Ley 8.597, Hospital Pereyra, El Sauce, Godoy Cruz, Guaymallén."
        )
        with open(tmp_path, "rb") as f:
            res = cliente.audio.transcriptions.create(
                file=(tmp_path, f.read()),
                model="whisper-large-v3",
                language="es",
                prompt=prompt_clinico,
                temperature=0.0
            )
        os.remove(tmp_path)
        return res.text.strip()
    except Exception as e:
        st.warning(f"No se pudo transcribir el audio: {e}")
        return ""


def _correr_edge_en_hilo(texto: str, voz: str, rate: str, pitch: str) -> str:
    """Ejecuta Edge-TTS dentro de un ThreadPoolExecutor para evitar conflicto de event loop en Streamlit."""
    def _tarea():
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as tmp:
            ruta = tmp.name

        async def _guardar():
            com = edge_tts.Communicate(texto, voz, rate=rate, pitch=pitch)
            await com.save(ruta)

        loop.run_until_complete(_guardar())
        loop.close()
        with open(ruta, "rb") as f:
            b64 = base64.b64encode(f.read()).decode("utf-8")
        os.remove(ruta)
        return b64

    with ThreadPoolExecutor(max_workers=1) as ex:
        futuro = ex.submit(_tarea)
        return futuro.result(timeout=15)


def sintetizar_voz(texto: str, caso: dict, emocion: str) -> tuple[str, str]:
    """Devuelve (audio_base64, motor_usado)."""
    if not texto:
        return "", ""

    eleven_key = ""
    try:
        eleven_key = st.secrets.get("ELEVENLABS_API_KEY", "")
    except Exception:
        pass
    if not eleven_key:
        eleven_key = os.environ.get("ELEVENLABS_API_KEY", "")

    prosodia = caso.get("prosodia_base", {"rate": "+0%", "pitch": "+0Hz", "stability": 0.5, "style": 0.5})
    estabilidad = prosodia.get("stability", 0.5)
    estilo = prosodia.get("style", 0.5)
    rate = prosodia.get("rate", "+0%")
    pitch = prosodia.get("pitch", "+0Hz")

    if emocion in ["suspicaz", "tenso", "irritable", "desafiante", "agitado"]:
        estabilidad = max(0.25, estabilidad - 0.14)
        estilo = min(0.95, estilo + 0.18)
    elif emocion in ["melancolico", "apagado", "perplejo", "confundido"]:
        estabilidad = min(0.80, estabilidad + 0.12)

    if eleven_key:
        try:
            voice_id = caso.get("voz_elevenlabs_id", "ErXwobaYiN019PkySvjV")
            url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
            headers = {
                "Accept": "audio/mpeg",
                "Content-Type": "application/json",
                "xi-api-key": eleven_key.strip()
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
                return base64.b64encode(resp.content).decode("utf-8"), "ElevenLabs Neuronal HD"
        except Exception:
            pass

    try:
        voz_edge = caso.get("voz_edge", "es-AR-TomasNeural")
        b64 = _correr_edge_en_hilo(texto, voz_edge, rate, pitch)
        return b64, f"Voz Neuronal ({voz_edge})"
    except Exception:
        return "", ""


def renderizar_reproductor(audio_b64: str, motor: str, autoplay: bool = True):
    if not audio_b64:
        return
    auto = "autoplay" if autoplay else ""
    st.caption(f"Motor vocal activo: **{motor}**")
    st.markdown(f"""
    <audio controls {auto} style="width: 100%; height: 36px; margin-bottom: 10px;">
        <source src="data:audio/mp3;base64,{audio_b64}" type="audio/mp3">
    </audio>
    """, unsafe_allow_html=True)

# -------------------------------------------------------------------------
# MOTORES DE IA CLÍNICA Y PEDAGÓGICA
# -------------------------------------------------------------------------
def procesar_turno_entrevista(pregunta: str, caso: dict):
    cliente = obtener_groq()
    if not cliente:
        st.error("Configurá GROQ_API_KEY en los Secrets de Streamlit Cloud para iniciar.")
        return

    mensajes = [
        {
            "role": "system",
            "content": (
                f"{caso['prompt_paciente']}\n\n"
                f"ESTADO ACTUAL DEL VÍNCULO: Alianza={st.session_state.alianza}/100, "
                f"Reticencia={st.session_state.reticencia}/100. "
                "Respondé ÚNICAMENTE con un objeto JSON válido."
            )
        }
    ]
    for t in st.session_state.historial:
        mensajes.append({"role": "user", "content": t["equipo"]})
        mensajes.append({
            "role": "assistant",
            "content": json.dumps({
                "observacion_conductual": t["observacion"],
                "respuesta_verbal": t["paciente"],
                "estado_emocional": t["emocion"],
                "delta_alianza": 0,
                "delta_reticencia": 0
            }, ensure_ascii=False)
        })
    mensajes.append({"role": "user", "content": pregunta})

    try:
        comp = cliente.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=mensajes,
            temperature=0.65,
            max_tokens=500,
            response_format={"type": "json_object"}
        )
        data = json.loads(comp.choices[0].message.content)
        obs = data.get("observacion_conductual", "Observa al equipo en silencio.")
        resp = data.get("respuesta_verbal", "...")
        emocion = data.get("estado_emocional", "neutral")
        d_ali = int(data.get("delta_alianza", 0))
        d_ret = int(data.get("delta_reticencia", 0))

        st.session_state.alianza = max(0, min(100, st.session_state.alianza + d_ali))
        st.session_state.reticencia = max(0, min(100, st.session_state.reticencia + d_ret))
        st.session_state.estado_emocional = emocion

        audio_b64, motor_voz = sintetizar_voz(resp, caso, emocion)

        st.session_state.historial.append({
            "equipo": pregunta,
            "observacion": obs,
            "paciente": resp,
            "emocion": emocion,
            "audio_b64": audio_b64,
            "motor_voz": motor_voz
        })
        st.session_state.pista_socratica = ""
    except Exception as e:
        st.error(f"Error al generar respuesta del paciente: {e}")


def generar_pista_socratica(caso: dict) -> str:
    cliente = obtener_groq()
    if not cliente:
        return "Falta configurar GROQ_API_KEY."
    resumen = "\n".join([
        f"Equipo: {t['equipo']} | Conducta: {t['observacion']} | Paciente: {t['paciente']}"
        for t in st.session_state.historial[-6:]
    ])
    prompt = f"""
    Sos un Jefe de Residentes y Docente de Semiología Psiquiátrica en Mendoza.
    Caso: {caso['titulo']} ({caso['contexto_sala']}).
    Últimos intercambios:
    {resumen if resumen else 'La entrevista aún no ha comenzado.'}
    Alianza: {st.session_state.alianza}/100 | Reticencia: {st.session_state.reticencia}/100.
    Brindá UNA orientación pedagógica socrática breve (máx. 4 líneas) para residentes de psiquiatría, psicología y trabajo social SIN revelar el diagnóstico. Señalá algún signo no verbal, esfera del EPA pendiente de explorar o pregunta abierta sugerida.
    """
    comp = cliente.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.5,
        max_tokens=220
    )
    return comp.choices[0].message.content.strip()


def generar_caso_clinico_ia(consigna: str, genero_voz: str) -> dict:
    cliente = obtener_groq()
    if not cliente:
        return {}
    voz_11 = "EXAVITQu4vr4xnSDxMaL" if genero_voz == "Femenina" else "ErXwobaYiN019PkySvjV"
    voz_ed = "es-AR-ElenaNeural" if genero_voz == "Femenina" else "es-AR-TomasNeural"

    prompt = f"""
    Creá un caso clínico inédito, realista y de excelencia académica para un ateneo interdisciplinario de residencias de salud mental (Psiquiatría, Psicología y Trabajo Social) en Mendoza, Argentina.
    Consigna solicitada por el docente: {consigna}
    Género del paciente: {genero_voz}.

    Basate estrictamente en la semiología clásica (Pereyra, Vallejo Ruiloba, Betta, Jaspers) y la Ley 26.657 / Ley 8.597 de Mendoza.
    Devolvé ÚNICAMENTE un JSON válido con esta estructura exacta:
    {{
      "titulo": "Título atractivo del caso con ámbito",
      "nivel": "Nivel y ejes clínicos principales",
      "contexto_sala": "Descripción breve del contexto de ingreso en Mendoza",
      "datos_filiatorios": "Nombre ficticio, edad, ocupación, red socio-familiar y departamento de Mendoza",
      "esferas_modelo": {{
        "1. Presentación y actitud": "...",
        "2. Conciencia": "...",
        "3. Orientación": "...",
        "4. Atención": "...",
        "5. Memoria": "...",
        "6. Sensopercepción": "...",
        "7. Pensamiento (Curso y Contenido)": "...",
        "8. Lenguaje": "...",
        "9. Afectividad": "...",
        "10. Psicomotricidad": "...",
        "11. Juicio de realidad": "...",
        "12. Insight": "..."
      }},
      "conducta_legal_modelo": "Fundamentación detallada según Ley 26.657 (riesgo cierto e inminente Art. 20, presunción de capacidad Art. 3/5) y rol de Psiquiatría, Psicología y Trabajo Social.",
      "prompt_paciente": "Instrucciones detalladas en segunda persona ('Sos...') con voseo mendocino natural, síntomas a actuar sin nombrar términos técnicos, reacción ante confrontación vs empatía, e instrucción final de responder siempre en JSON con observacion_conductual, respuesta_verbal, estado_emocional, delta_alianza y delta_reticencia."
    }}
    """
    comp = cliente.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=2000,
        response_format={"type": "json_object"}
    )
    nuevo = json.loads(comp.choices[0].message.content)
    nuevo["voz_elevenlabs_id"] = voz_11
    nuevo["voz_edge"] = voz_ed
    nuevo["prosodia_base"] = {"rate": "+0%", "pitch": "+0Hz", "stability": 0.48, "style": 0.65}
    return nuevo


def auditar_ateneo(caso: dict, datos_res: dict) -> dict:
    cliente = obtener_groq()
    if not cliente:
        return {}
    transcripcion = "\n".join([
        f"Turno {i+1} - Equipo: {t['equipo']}\n  [Conducta]: {t['observacion']}\n  [Paciente]: {t['paciente']}"
        for i, t in enumerate(st.session_state.historial)
    ])
    prompt = f"""
    Actuá como Tribunal Académico de Residencias de Salud Mental de Mendoza (Psiquiatría, Psicología y Trabajo Social).
    Evaluá con rigor fenomenológico, neurobiológico y jurídico el desempeño del equipo.

    === CORPUS BIBLIOGRÁFICO Y LEGAL ===
    {CORPUS_ACADEMICO_Y_LEGAL}

    === CASO CLÍNICO Y MODELO ===
    Caso: {caso['titulo']}
    Esferas Modelo: {json.dumps(caso['esferas_modelo'], ensure_ascii=False)}
    Conducta Legal Modelo: {caso['conducta_legal_modelo']}

    === ENTREVISTA EN VIVO ===
    {transcripcion if transcripcion else 'No se realizaron preguntas en el consultorio.'}
    Alianza final: {st.session_state.alianza}/100 | Reticencia final: {st.session_state.reticencia}/100.

    === REGISTRO HSI DE LOS RESIDENTES ===
    Motivo de consulta: {datos_res['motivo_consulta']}
    Enfermedad actual: {datos_res['enfermedad_actual']}
    EPA: {json.dumps(datos_res['epa'], ensure_ascii=False)}
    Conducta legal: {datos_res['conducta_legal']}

    Devolvé ÚNICAMENTE un JSON válido con estas claves:
    {{
      "puntaje_total": entero 0-100,
      "ejes": {{
        "Rigor Semiologico (30%)": entero 0-100,
        "Tecnica de Entrevista y Alianza (25%)": entero 0-100,
        "Exploracion de Riesgo y Seguridad (20%)": entero 0-100,
        "Encuadre Medico-Legal Ley 26.657 (15%)": entero 0-100,
        "Mirada Interdisciplinaria (10%)": entero 0-100
      }},
      "capa_semiologica": "Comparación detallada esfera por esfera citando frases textuales del paciente y criterios de Pereyra, Vallejo Ruiloba, Betta, Capponi o Schneider.",
      "capa_neurobiologica": "Fisiopatología funcional del cuadro y diagnósticos diferenciales orgánicos/tóxicos exigibles.",
      "capa_legal": "Dictamen estricto sobre riesgo cierto e inminente (Art. 20 Ley 26.657 / Dec. 603/13), Ley 8.597 Mendoza y articulación entre Psiquiatría, Psicología y Trabajo Social.",
      "analisis_entrevista": "Momentos bisagra de la entrevista, aciertos, omisiones y sesgos cognitivos detectados.",
      "bibliografia": "Referencias bibliográficas y normativas aplicadas."
    }}
    """
    comp = cliente.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.35,
        max_tokens=2200,
        response_format={"type": "json_object"}
    )
    return json.loads(comp.choices[0].message.content)

# -------------------------------------------------------------------------
# CABECERA Y SELECTOR DE CASO
# -------------------------------------------------------------------------
st.markdown("""
<div class="clinical-header">
    <h1>Simulador Clínico y Aula Magna de Semiología Psiquiátrica (EPA)</h1>
    <p>Entrenamiento Interdisciplinario en Razonamiento Fenomenológico, Entrevista Clínica y Ley 26.657 · Mendoza</p>
</div>
""", unsafe_allow_html=True)

c_sel, c_proy, c_reset = st.columns([5, 2, 2])
with c_sel:
    opciones = {k: v["titulo"] for k, v in st.session_state.casos_disponibles.items()}
    seleccion = st.selectbox(
        "Caso Clínico Activo:",
        options=list(opciones.keys()),
        format_func=lambda x: opciones[x],
        index=list(opciones.keys()).index(st.session_state.caso_id)
    )
    if seleccion != st.session_state.caso_id:
        st.session_state.caso_id = seleccion
        st.session_state.historial = []
        st.session_state.alianza = 50
        st.session_state.reticencia = 45
        st.session_state.estado_emocional = "neutral"
        st.session_state.pista_socratica = ""
        st.session_state.auditoria_resultado = None
        st.session_state.inicio_tiempo = time.time()
        st.rerun()

with c_proy:
    st.write("")
    st.session_state.modo_proyector = st.toggle("Modo Proyector / Auditorio", value=st.session_state.modo_proyector)

with c_reset:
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

caso_actual = st.session_state.casos_disponibles[st.session_state.caso_id]

# -------------------------------------------------------------------------
# PESTAÑAS PRINCIPALES
# -------------------------------------------------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "1. Consultorio en Vivo (Voz y Texto)",
    "2. Historia Clínica HSI, Auditoría y PDF",
    "3. Generador de Casos Clínicos a Medida",
    "4. Aula Pedagógica: Analogías, Ejemplos y Entrenador"
])

# =========================================================================
# TAB 1: CONSULTORIO EN VIVO
# =========================================================================
with tab1:
    st.info(f"**Contexto:** {caso_actual['contexto_sala']}  \n**Filiación:** {caso_actual['datos_filiatorios']}")

    col_chat, col_side = st.columns([7, 3], gap="large")

    with col_chat:
        if not st.session_state.historial:
            st.markdown("""
            <div class="paciente-card">
                <span class="tag-prosodia">Paciente en sala · Esperando apertura de entrevista</span>
                <div class="observacion-conductual">El paciente toma asiento frente al equipo interdisciplinario. Observa el consultorio con cautela mientras aguarda que inicien el diálogo.</div>
                <p class="discurso-paciente">«Buenas... ¿ustedes son los que me van a atender hoy?»</p>
            </div>
            """, unsafe_allow_html=True)

        for idx, t in enumerate(st.session_state.historial):
            st.markdown(f"""
            <div class="equipo-card">
                <div class="equipo-label">Equipo Interdisciplinario · Turno {idx + 1}</div>
                <p class="equipo-texto">{t['equipo']}</p>
            </div>
            """, unsafe_allow_html=True)

            es_ultimo = (idx == len(st.session_state.historial) - 1)
            st.markdown(f"""
            <div class="paciente-card">
                <span class="tag-prosodia">Prosodia / Estado afectivo: {t['emocion']}</span>
                <div class="observacion-conductual">{t['observacion']}</div>
                <p class="discurso-paciente">«{t['paciente']}»</p>
            </div>
            """, unsafe_allow_html=True)

            if t.get("audio_b64"):
                renderizar_reproductor(t["audio_b64"], t.get("motor_voz", "Voz Neuronal"), autoplay=es_ultimo)

        st.markdown("---")
        st.markdown("##### Hablar por Micrófono al Paciente")
        audio_nativo = st.audio_input("Grabá tu pregunta y enviá al detener:", key=f"audio_in_{len(st.session_state.historial)}")
        if audio_nativo is not None:
            bytes_audio = audio_nativo.read()
            hash_actual = hashlib.md5(bytes_audio).hexdigest()
            if hash_actual != st.session_state.hash_audio_procesado and len(bytes_audio) > 500:
                st.session_state.hash_audio_procesado = hash_actual
                with st.spinner("Transcribiendo con Whisper Large-v3..."):
                    texto_voz = transcribir_audio(bytes_audio)
                if texto_voz:
                    with st.spinner("El paciente está respondiendo..."):
                        procesar_turno_entrevista(texto_voz, caso_actual)
                    st.rerun()

    with col_side:
        st.markdown('<div class="panel-caja">', unsafe_allow_html=True)
        st.markdown("#### Termómetro Vincular")
        mins = int((time.time() - st.session_state.inicio_tiempo) // 60)
        st.write(f"**Duración:** {mins} min · **Turnos:** {len(st.session_state.historial)}")
        st.caption(f"Alianza Terapéutica: **{st.session_state.alianza}%**")
        st.progress(st.session_state.alianza / 100)
        st.caption(f"Reticencia / Defensa: **{st.session_state.reticencia}%**")
        st.progress(st.session_state.reticencia / 100)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="panel-caja">', unsafe_allow_html=True)
        st.markdown("#### Supervisor Socrático")
        st.caption("Pista docente en vivo sin revelar el diagnóstico.")
        if st.button("Solicitar Pista de Supervisión", use_container_width=True):
            with st.spinner("Analizando entrevista..."):
                st.session_state.pista_socratica = generar_pista_socratica(caso_actual)
        if st.session_state.pista_socratica:
            st.markdown(f'<div class="caja-socratica">{st.session_state.pista_socratica}</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown('<div class="panel-caja">', unsafe_allow_html=True)
        st.markdown("#### Libreta de Hallazgos")
        st.session_state.notas_equipo = st.text_area(
            "Anotaciones rápidas del equipo:",
            value=st.session_state.notas_equipo,
            height=160,
            placeholder="Anotá citas textuales, signos observados o datos sociales..."
        )
        st.markdown('</div>', unsafe_allow_html=True)

    # Barra de entrada de texto nativa fija abajo (infalible)
    mensaje_escrito = st.chat_input("Escribí tu pregunta o intervención al paciente y presioná Enter...")
    if mensaje_escrito and mensaje_escrito.strip():
        with st.spinner("El paciente está respondiendo..."):
            procesar_turno_entrevista(mensaje_escrito.strip(), caso_actual)
        st.rerun()

# =========================================================================
# TAB 2: ARMADO DEL EPA, AUDITORÍA Y DESCARGA PDF HSI
# =========================================================================
with tab2:
    st.markdown("### Redacción de Historia de Salud Integrada (HSI) y Auditoría Académica")
    st.caption("Completen cada campo técnico como en la historia clínica hospitalaria para recibir devolución argumentada.")

    c_mc, c_ea = st.columns(2)
    with c_mc:
        motivo_consulta = st.text_area(
            "Motivo de Consulta (Texto entrecomillado del paciente + motivo técnico):",
            height=100,
            placeholder='Ej.: "Me cortan los pensamientos desde el tablero". Insomnio e ideación persecutoria de 72 hs.'
        )
    with c_ea:
        enfermedad_actual = st.text_area(
            "Antecedentes de la Enfermedad Actual (Evolución, desencadenantes, red):",
            height=100,
            placeholder="Cronología del cuadro, antecedentes, consumo de sustancias y red socio-familiar en Mendoza..."
        )

    st.markdown("#### Examen del Estado Psíquico Actual (12 Esferas Clásicas)")
    esferas_keys = list(caso_actual["esferas_modelo"].keys())
    epa_inputs = {}
    col_e1, col_e2 = st.columns(2)
    for i, esfera in enumerate(esferas_keys):
        with (col_e1 if i < 6 else col_e2):
            epa_inputs[esfera] = st.text_input(
                esfera,
                key=f"epa_{st.session_state.caso_id}_{i}",
                placeholder="Consignar hallazgos semiológicos..."
            )

    conducta_legal = st.text_area(
        "Evaluación de Riesgo Cierto e Inminente y Conducta Interdisciplinaria (Ley 26.657 / Ley 8.597):",
        height=120,
        placeholder="Fundamentar presencia o ausencia de riesgo cierto e inminente (Art. 20), descartes orgánicos y plan articulado de Psiquiatría, Psicología y Trabajo Social..."
    )

    if st.button("Auditar EPA y Generar Dictamen + PDF HSI", type="primary", use_container_width=True):
        datos_res = {
            "motivo_consulta": motivo_consulta,
            "enfermedad_actual": enfermedad_actual,
            "epa": epa_inputs,
            "conducta_legal": conducta_legal
        }
        with st.spinner("Auditando con criterios de Pereyra, Vallejo, Betta y Ley 26.657..."):
            aud = auditar_ateneo(caso_actual, datos_res)
            if aud:
                st.session_state.auditoria_resultado = aud
                st.session_state.ultimo_datos_res = datos_res

    if st.session_state.auditoria_resultado:
        aud = st.session_state.auditoria_resultado
        st.markdown("---")
        st.markdown(f"## Índice Global de Precisión Clínica: `{aud.get('puntaje_total', 0)} / 100`")

        cols_m = st.columns(5)
        for idx_m, (k_eje, v_eje) in enumerate(aud.get("ejes", {}).items()):
            with cols_m[idx_m]:
                st.metric(label=k_eje, value=f"{v_eje}%")

        st.markdown("#### Capa 1 · Precisión Semiológica y Traducción Fenomenológica")
        st.write(aud.get("capa_semiologica", ""))

        st.markdown("#### Capa 2 · Correlato Neurobiológico y Diagnóstico Diferencial")
        st.write(aud.get("capa_neurobiologica", ""))

        st.markdown("#### Capa 3 · Dictamen Jurídico-Institucional e Interdisciplinario (Mendoza)")
        st.write(aud.get("capa_legal", ""))

        st.markdown("#### Análisis de Entrevista y Sesgos Cognitivos")
        st.write(aud.get("analisis_entrevista", ""))

        with st.expander("Ver Bibliografía y Normativa Citada"):
            st.write(aud.get("bibliografia", ""))

        texto_hsi = (
            f"MOTIVO DE CONSULTA:\n{st.session_state.ultimo_datos_res['motivo_consulta']}\n\n"
            f"ENFERMEDAD ACTUAL:\n{st.session_state.ultimo_datos_res['enfermedad_actual']}\n\n"
            f"EXAMEN DEL ESTADO PSÍQUICO ACTUAL (EPA):\n" +
            "\n".join([f"- {k}: {v}" for k, v in st.session_state.ultimo_datos_res["epa"].items()]) +
            f"\n\nEVALUACIÓN DE RIESGO Y CONDUCTA INTERDISCIPLINARIA (LEY 26.657 / LEY 8.597):\n"
            f"{st.session_state.ultimo_datos_res['conducta_legal']}"
        )
        with st.expander("Texto Plano Listo para Pegar en HSI"):
            st.code(texto_hsi, language="text")

        pdf_bytes = generar_pdf_hsi(caso_actual, st.session_state.ultimo_datos_res, aud)
        st.download_button(
            label="Descargar Historia Clínica HSI + Auditoría Completa (PDF)",
            data=pdf_bytes,
            file_name=f"HSI_EPA_{st.session_state.caso_id}.pdf",
            mime="application/pdf",
            use_container_width=True
        )

# =========================================================================
# TAB 3: GENERADOR INFINITO DE CASOS CLÍNICOS A MEDIDA
# =========================================================================
with tab3:
    st.markdown("### Generador de Casos Clínicos Interdisciplinarios a Medida")
    st.write("Creá un paciente nuevo en segundos según el tema específico que quieras entrenar con los residentes.")

    consigna_caso = st.text_area(
        "Describí el cuadro clínico, contexto asistencial y desafío legal/social que querés generar:",
        height=110,
        placeholder="Ej.: Mujer de 38 años en puerperio tardío traída a guardia en San Martín, Mendoza, con cuadro depresivo grave con síntomas psicóticos congruentes, riesgo para sí y dilema de internación conjunta o red familiar..."
    )
    genero_pac = st.radio("Voz del paciente a generar:", ["Femenina", "Masculina"], horizontal=True)

    if st.button("Crear Nuevo Paciente Simulado y Cargar en Consultorio", type="primary"):
        if consigna_caso.strip():
            with st.spinner("Diseñando historia longitudinal, semiología modelo y encuadre legal..."):
                nuevo_c = generar_caso_clinico_ia(consigna_caso.strip(), genero_pac)
                if nuevo_c:
                    nuevo_id = f"caso_custom_{len(st.session_state.casos_disponibles) + 1}"
                    st.session_state.casos_disponibles[nuevo_id] = nuevo_c
                    st.session_state.caso_id = nuevo_id
                    st.session_state.historial = []
                    st.session_state.alianza = 50
                    st.session_state.reticencia = 45
                    st.session_state.auditoria_resultado = None
                    st.success(f"¡Caso creado con éxito: {nuevo_c['titulo']}! Ya está activo en la Pestaña 1.")
        else:
            st.warning("Escribí una consigna clínica antes de generar el caso.")

# =========================================================================
# TAB 4: AULA PEDAGÓGICA (ANALOGÍAS, EJEMPLOS Y ENTRENADOR FENOMENOLÓGICO)
# =========================================================================
with tab4:
    st.markdown("### Aula Magna de Semiología: Analogías, Ejemplos Comentados y Práctica Guiada")

    sub1, sub2, sub3 = st.tabs([
        "Guía Maestra con Analogías Clínicas",
        "Entrevistas Modelo Comentadas",
        "Entrenador de Traducción Fenomenológica"
    ])

    with sub1:
        for mod in MODULO_PEDAGOGICO_GUIA:
            with st.expander(f"{mod['titulo']} ({mod['autores']})", expanded=True):
                st.write(mod["explicacion"])
                st.info(f"**Analogía pedagógica:** {mod['analogia']}")
                st.success(f"**Ejemplo práctico en HSI:** {mod['ejemplo_clinico']}")

    with sub2:
        for ej in ENTREVISTAS_EJEMPLO_COMENTADAS:
            st.markdown(f"#### {ej['titulo']}")
            st.caption(f"Escenario: {ej['caso_tipo']}")
            for t_ej in ej["turnos"]:
                st.markdown(f"**{t_ej['rol']}:** *«{t_ej['texto']}»*")
                st.warning(t_ej["comentario_docente"])
            st.markdown("---")

    with sub3:
        st.markdown("#### Laboratorio: Del Relato Vulgar al Lenguaje Semiológico")
        st.write("Escribí una frase textual que diría un paciente y practicá cómo traducirla al EPA. El docente virtual evaluará tu precisión.")
        frase_pac = st.text_input(
            "Frase textual del paciente:",
            value="Siento que cuando camino por la calle la gente me mira raro porque saben lo que hice, y adentro de mi cabeza una voz me repite que soy un fracaso."
        )
        intento_res = st.text_area(
            "Tu traducción semiológica para el EPA:",
            placeholder="Ej.: Autorreferencialidad delirante, pseudoalucinación auditiva intrapsíquica de contenido peyorativo..."
        )
        if st.button("Evaluar Traducción Semiológica"):
            cli = obtener_groq()
            if cli and intento_res.strip():
                with st.spinner("Analizando precisión fenomenológica..."):
                    comp = cli.chat.completions.create(
                        model="llama-3.3-70b-versatile",
                        messages=[{
                            "role": "user",
                            "content": (
                                f"Como profesor de semiología psiquiátrica (Pereyra, Vallejo, Betta), evaluá la traducción semiológica del residente.\n"
                                f"Frase del paciente: '{frase_pac}'\n"
                                f"Traducción del residente: '{intento_res}'\n"
                                "Explicá qué acertó, qué confundió y cuál es la formulación semiológica exacta fundamentada."
                            )
                        }],
                        temperature=0.4,
                        max_tokens=450
                    )
                    st.session_state.feedback_traduccion = comp.choices[0].message.content
        if st.session_state.feedback_traduccion:
            st.markdown(st.session_state.feedback_traduccion)
