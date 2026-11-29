import streamlit as st

def inyectar_estilos(modo_proyector: bool = False):
    escala = "1.18" if modo_proyector else "1.0"
    fuente_chat = "1.22rem" if modo_proyector else "1.04rem"
    fuente_obs = "1.02rem" if modo_proyector else "0.88rem"

    css = f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap');

    :root {{
        --bg-app: #F8FAFC;
        --bg-card: #FFFFFF;
        --bg-obs: #FEFCE8;
        --border-obs: #FDE047;
        --text-primary: #0F172A;
        --text-secondary: #475569;
        --accent-clinical: #0D9488;
        --accent-deep: #1E3A8A;
        --accent-alert: #B45309;
        --border-subtle: #E2E8F0;
    }}

    html, body, [class*="css"] {{
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        background-color: var(--bg-app);
        color: var(--text-primary);
        font-size: calc(16px * {escala});
    }}

    /* Ocultar interfaz nativa de Streamlit */
    #MainMenu {{visibility: hidden;}}
    footer {{visibility: hidden;}}
    header {{visibility: hidden;}}
    .block-container {{
        padding-top: 1.4rem !important;
        padding-bottom: 2.5rem !important;
        max-width: 1380px !important;
    }}

    /* Cabecera institucional */
    .clinical-header {{
        background: linear-gradient(135deg, #0F172A 0%, #1E293B 100%);
        color: #FFFFFF;
        padding: 1.35rem 1.8rem;
        border-radius: 14px;
        margin-bottom: 1.4rem;
        box-shadow: 0 4px 20px rgba(15, 23, 42, 0.08);
        border-left: 6px solid #0D9488;
    }}
    .clinical-header h1 {{
        font-family: 'Inter', sans-serif;
        font-weight: 700;
        font-size: 1.45rem;
        margin: 0 0 0.25rem 0;
        letter-spacing: -0.02em;
        color: #F8FAFC;
    }}
    .clinical-header p {{
        margin: 0;
        font-size: 0.9rem;
        color: #CBD5E1;
    }}

    /* Tarjetas de diálogo del paciente */
    .paciente-card {{
        background-color: var(--bg-card);
        border: 1px solid var(--border-subtle);
        border-left: 4px solid var(--accent-clinical);
        border-radius: 12px;
        padding: 1.1rem 1.35rem;
        margin-bottom: 1rem;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }}
    .observacion-conductual {{
        background-color: var(--bg-obs);
        border: 1px solid #FEF08A;
        border-radius: 8px;
        padding: 0.55rem 0.85rem;
        margin-bottom: 0.75rem;
        font-family: 'Inter', sans-serif;
        font-style: italic;
        font-size: {fuente_obs};
        color: #713F12;
        line-height: 1.45;
    }}
    .discurso-paciente {{
        font-family: 'Source Serif 4', Georgia, serif;
        font-size: {fuente_chat};
        line-height: 1.62;
        color: #0F172A;
        margin: 0;
    }}
    .tag-prosodia {{
        display: inline-block;
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        color: #0F766E;
        background-color: #CCFBF1;
        padding: 0.18rem 0.6rem;
        border-radius: 999px;
        margin-bottom: 0.55rem;
    }}

    /* Tarjetas de diálogo del equipo entrevistador */
    .equipo-card {{
        background-color: #EFF6FF;
        border: 1px solid #BFDBFE;
        border-right: 4px solid #1D4ED8;
        border-radius: 12px;
        padding: 0.95rem 1.25rem;
        margin-bottom: 1rem;
        margin-left: 3.5rem;
    }}
    .equipo-label {{
        font-size: 0.76rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #1E40AF;
        margin-bottom: 0.3rem;
    }}
    .equipo-texto {{
        font-family: 'Inter', sans-serif;
        font-size: 0.98rem;
        color: #1E293B;
        margin: 0;
        line-height: 1.5;
    }}

    /* Paneles laterales y cajas pedagógicas */
    .panel-caja {{
        background-color: #FFFFFF;
        border: 1px solid var(--border-subtle);
        border-radius: 12px;
        padding: 1.15rem;
        margin-bottom: 1rem;
        box-shadow: 0 1px 4px rgba(0,0,0,0.03);
    }}
    .caja-socratica {{
        background-color: #FFFBEB;
        border: 1px solid #FCD34D;
        border-left: 4px solid #D97706;
        border-radius: 10px;
        padding: 1rem 1.15rem;
        margin-top: 0.75rem;
        font-size: 0.92rem;
        color: #78350F;
        line-height: 1.55;
    }}

    /* Badges de métricas */
    .metric-pill {{
        background: #F1F5F9;
        border-radius: 8px;
        padding: 0.65rem 0.85rem;
        margin-bottom: 0.6rem;
        border: 1px solid #E2E8F0;
    }}
    .metric-title {{
        font-size: 0.78rem;
        font-weight: 600;
        color: #64748B;
        text-transform: uppercase;
    }}
    .metric-val {{
        font-size: 1.15rem;
        font-weight: 700;
        color: #0F172A;
    }}

    /* Botones estilizados */
    .stButton > button {{
        border-radius: 8px !important;
        font-weight: 600 !important;
        transition: all 0.15s ease !important;
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)
