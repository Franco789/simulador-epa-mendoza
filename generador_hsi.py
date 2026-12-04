from fpdf import FPDF
from datetime import datetime

def _limpiar_texto(texto: str) -> str:
    if not texto:
        return ""
    reemplazos = {
        "\u201c": '"', "\u201d": '"', "\u2018": "'", "\u2019": "'",
        "\u2014": "-", "\u2013": "-", "\u2022": "*", "\u2026": "...",
        "«": '"', "»": '"', "—": "-", "–": "-"
    }
    for k, v in reemplazos.items():
        texto = texto.replace(k, v)
    return texto.encode("latin-1", "replace").decode("latin-1")


class PDFHistoriaClinica(FPDF):
    def header(self):
        self.set_fill_color(15, 23, 42)
        self.rect(0, 0, 210, 22, "F")
        self.set_font("Helvetica", "B", 11)
        self.set_text_color(255, 255, 255)
        self.set_xy(12, 6)
        self.cell(0, 5, _limpiar_texto("HISTORIA DE SALUD INTEGRADA (HSI) - SALUD MENTAL MENDOZA"), new_x="LMARGIN", new_y="NEXT")
        self.set_font("Helvetica", "", 8)
        self.set_text_color(203, 213, 225)
        self.set_x(12)
        self.cell(0, 4, _limpiar_texto("Ateneo Interdisciplinario de Semiologia Psiquiatrica (EPA) y Marco Legal (Ley 26.657 / Ley 8.597)"), new_x="LMARGIN", new_y="NEXT")
        self.ln(8)

    def footer(self):
        self.set_y(-14)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(100, 116, 139)
        fecha = datetime.now().strftime("%d/%m/%Y %H:%M")
        self.cell(0, 8, _limpiar_texto(f"Simulador Clinico Interdisciplinario | Generado: {fecha} | Pagina {self.page_no()}"), align="C")


def generar_pdf_hsi(caso: dict, datos_residentes: dict, auditoria: dict) -> bytes:
    pdf = PDFHistoriaClinica()
    pdf.set_auto_page_break(auto=True, margin=18)
    pdf.add_page()

    pdf.set_font("Helvetica", "B", 12)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(0, 8, _limpiar_texto(f"1. DATOS DEL CASO: {caso['titulo']}"), new_x="LMARGIN", new_y="NEXT")
    pdf.set_draw_color(13, 148, 136)
    pdf.set_line_width(0.6)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(3)

    pdf.set_font("Helvetica", "", 9.5)
    pdf.set_text_color(30, 41, 59)
    pdf.multi_cell(0, 5.5, _limpiar_texto(f"Filiacion: {caso['datos_filiatorios']}\nContexto Asistencial: {caso['contexto_sala']}"))
    pdf.ln(4)

    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(0, 7, _limpiar_texto("2. MOTIVO DE CONSULTA Y ANTECEDENTES DE ENFERMEDAD ACTUAL"), new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.cell(0, 5.5, _limpiar_texto("Motivo de Consulta (Redaccion del Equipo):"), new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 9.5)
    pdf.multi_cell(0, 5.2, _limpiar_texto(datos_residentes.get("motivo_consulta", "No consignado.")))
    pdf.ln(2)

    pdf.set_font("Helvetica", "B", 9.5)
    pdf.cell(0, 5.5, _limpiar_texto("Enfermedad Actual (Sintesis Clinica):"), new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 9.5)
    pdf.multi_cell(0, 5.2, _limpiar_texto(datos_residentes.get("enfermedad_actual", "No consignada.")))
    pdf.ln(4)

    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(0, 7, _limpiar_texto("3. EXAMEN DEL ESTADO PSIQUICO ACTUAL (EPA) - REGISTRO VS. FORMULACION MODELO"), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    epa_res = datos_residentes.get("epa", {})
    epa_mod = caso.get("esferas_modelo", {})

    for esfera, texto_modelo in epa_mod.items():
        texto_equipo = epa_res.get(esfera, "Sin registro.")
        pdf.set_fill_color(241, 245, 249)
        pdf.set_font("Helvetica", "B", 9)
        pdf.set_text_color(15, 23, 42)
        pdf.cell(0, 6, _limpiar_texto(f"  {esfera}"), new_x="LMARGIN", new_y="NEXT", fill=True)

        pdf.set_font("Helvetica", "", 8.8)
        pdf.set_text_color(30, 58, 138)
        pdf.multi_cell(0, 4.8, _limpiar_texto(f"Registro Residentes: {texto_equipo}"))
        pdf.set_text_color(15, 118, 110)
        pdf.multi_cell(0, 4.8, _limpiar_texto(f"Referencia Semiologica: {texto_modelo}"))
        pdf.ln(2)

    pdf.add_page()
    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(15, 23, 42)
    pdf.cell(0, 7, _limpiar_texto("4. EVALUACION DE RIESGO Y CONDUCTA INTERDISCIPLINARIA (LEY 26.657 / LEY 8.597)"), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(1)
    pdf.set_font("Helvetica", "B", 9.5)
    pdf.cell(0, 5.5, _limpiar_texto("Propuesta del Equipo de Residentes:"), new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 9.2)
    pdf.multi_cell(0, 5, _limpiar_texto(datos_residentes.get("conducta_legal", "No consignada.")))
    pdf.ln(3)

    pdf.set_font("Helvetica", "B", 9.5)
    pdf.set_text_color(15, 118, 110)
    pdf.cell(0, 5.5, _limpiar_texto("Encuadre Medico-Legal e Interdisciplinario de Referencia:"), new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", "", 9.2)
    pdf.set_text_color(30, 41, 59)
    pdf.multi_cell(0, 5, _limpiar_texto(caso.get("conducta_legal_modelo", "")))
    pdf.ln(5)

    pdf.set_font("Helvetica", "B", 11)
    pdf.set_text_color(15, 23, 42)
    puntaje = auditoria.get("puntaje_total", 0)
    pdf.cell(0, 7, _limpiar_texto(f"5. AUDITORIA ACADEMICA DEL ATENEO (INDICE GLOBAL: {puntaje}/100)"), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(2)

    for eje, val in auditoria.get("ejes", {}).items():
        pdf.set_font("Helvetica", "B", 9)
        pdf.cell(95, 5.5, _limpiar_texto(f"- {eje}:"))
        pdf.set_font("Helvetica", "", 9)
        pdf.cell(0, 5.5, _limpiar_texto(f"{val} / 100"), new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)

    secciones = [
        ("Capa 1 - Precision Semiologica y Traduccion Fenomenologica", auditoria.get("capa_semiologica", "")),
        ("Capa 2 - Correlato Neurobiologico y Diagnostico Diferencial", auditoria.get("capa_neurobiologica", "")),
        ("Capa 3 - Dictamen Juridico-Institucional e Interdisciplinario", auditoria.get("capa_legal", "")),
        ("Sesgos Cognitivos y Momentos Bisagra de la Entrevista", auditoria.get("analisis_entrevista", "")),
        ("Respaldo Bibliografico Citado", auditoria.get("bibliografia", ""))
    ]

    for titulo_sec, contenido_sec in secciones:
        pdf.set_font("Helvetica", "B", 9.5)
        pdf.set_text_color(30, 58, 138)
        pdf.cell(0, 6, _limpiar_texto(titulo_sec), new_x="LMARGIN", new_y="NEXT")
        pdf.set_font("Helvetica", "", 9)
        pdf.set_text_color(30, 41, 59)
        pdf.multi_cell(0, 4.8, _limpiar_texto(contenido_sec))
        pdf.ln(2.5)

    salida = pdf.output()
    if isinstance(salida, str):
        return salida.encode("latin-1")
    return bytes(salida)
