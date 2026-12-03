import base64
import os
import numpy as np
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(
    page_title="StructuralBeam Pro | Catálogo IPAC & Análisis 3D",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------
# ESTILO VISUAL PROFESIONAL + MENÚ LATERAL FIJO
# ---------------------------------------------------------
st.markdown(
    """
    <style>
    .stApp {
        background-color: #0b0f19;
        color: #f8fafc;
    }
    h1, h2, h3, h4, p, span, label, .stCaption {
        color: #f8fafc !important;
    }
    [data-testid="stMetricValue"] {
        color: #38bdf8 !important;
        font-weight: 700 !important;
    }
    [data-testid="stMetricLabel"] {
        color: #cbd5e1 !important;
        font-size: 15px !important;
    }
    /* --- MENÚ LATERAL IZQUIERDO FIJO --- */
    [data-testid="stSidebar"] {
        background-color: #111827;
        border-right: 1px solid #1e293b;
        min-width: 340px !important;
        max-width: 340px !important;
        transform: none !important;
        visibility: visible !important;
    }
    [data-testid="stSidebarCollapseButton"],
    [data-testid="collapsedControl"],
    button[kind="headerNoPadding"] {
        display: none !important;
    }
    div[data-testid="metric-container"] {
        background-color: #1e293b;
        border-left: 5px solid #38bdf8;
        padding: 15px;
        border-radius: 8px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
    }
    .catalog-card {
        background-color: #1e293b;
        border: 1px solid #334155;
        border-left: 5px solid #38bdf8;
        border-radius: 10px;
        padding: 18px;
        margin-bottom: 14px;
    }
    .rec-card {
        background-color: #111827;
        border: 1px solid #1e293b;
        border-top: 4px solid #10b981;
        border-radius: 10px;
        padding: 16px;
        height: 100%;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.35);
    }
    .badge-ipac {
        background-color: #0284c7;
        color: #ffffff;
        padding: 3px 10px;
        border-radius: 12px;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 0.5px;
    }
    .badge-optimo {
        background-color: #059669;
        color: #ffffff;
        padding: 3px 9px;
        border-radius: 10px;
        font-size: 11px;
        font-weight: 700;
    }
    </style>
""",
    unsafe_allow_html=True,
)


def cargar_logo_base64():
    posibles_nombres = [
        "logo_Fredy.png",
        "logo_Fredy.jpg",
        "logo_Fredy.jpeg",
        "logo_fredy.png",
        "logo_fredy.jpg",
    ]
    for nombre in posibles_nombres:
        if os.path.exists(nombre):
            ext = "jpeg" if nombre.lower().endswith((".jpg", ".jpeg")) else "png"
            with open(nombre, "rb") as f:
                return base64.b64encode(f.read()).decode(), ext
    return None, None


# ---------------------------------------------------------
# ENCABEZADO DE AUTORÍA (LOGO DE INGENIERÍA CENTRADO)
# ---------------------------------------------------------
logo_b64, logo_ext = cargar_logo_base64()

if logo_b64:
    st.markdown(
        f"""
        <div style="
            width: 100%;
            background-color: #0b0f19;
            border-radius: 12px;
            overflow: hidden;
            border: 1px solid #334155;
            border-left: 5px solid #38bdf8;
            margin-bottom: 22px;
            display: flex;
            justify-content: center;
            align-items: center;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.4);
        ">
            <img src="data:image/{logo_ext};base64,{logo_b64}" style="width: 100%; max-height: 160px; object-fit: contain; display: block;" alt="Desarrollado por Ingeniero Fredy Jara">
        </div>
        """,
        unsafe_allow_html=True,
    )

# ---------------------------------------------------------
# TÍTULO PRINCIPAL
# ---------------------------------------------------------
st.title("🏗️ StructuralBeam Pro: Catálogo IPAC & Simulación 3D de Vigas")
st.caption(
    "Base de Datos Comercial IPAC Ecuador (NTE INEN 1623 / ASTM A36 / A500 / A992) & Recomendación Estructural"
)

# ---------------------------------------------------------
# BASE DE DATOS EXTENSA DE PERFILES IPAC ECUADOR
# ---------------------------------------------------------
CATALOGO_IPAC = [
    # --- 1. CORREAS "G" ESTRUCTURALES IPAC (NTE INEN 1623 / ASTM A36) ---
    {"familia": "Correa G (IPAC)", "nombre": "Correa G 60x30x10x1.5 mm", "h": 60, "b": 30, "tw": 1.5, "tf": 1.5, "c": 10, "tipo": "G", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Correas livianas de cubierta y cerramientos laterales"},
    {"familia": "Correa G (IPAC)", "nombre": "Correa G 60x30x10x2.0 mm", "h": 60, "b": 30, "tw": 2.0, "tf": 2.0, "c": 10, "tipo": "G", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Correas de cubierta y estructuras secundarias"},
    {"familia": "Correa G (IPAC)", "nombre": "Correa G 80x40x15x1.5 mm", "h": 80, "b": 40, "tw": 1.5, "tf": 1.5, "c": 15, "tipo": "G", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Correas de techo en naves livianas y viviendas"},
    {"familia": "Correa G (IPAC)", "nombre": "Correa G 80x40x15x2.0 mm", "h": 80, "b": 40, "tw": 2.0, "tf": 2.0, "c": 15, "tipo": "G", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Correas de cubierta y viguetas secundarias"},
    {"familia": "Correa G (IPAC)", "nombre": "Correa G 80x40x15x3.0 mm", "h": 80, "b": 40, "tw": 3.0, "tf": 3.0, "c": 15, "tipo": "G", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Viguetas de entrepiso liviano y soportes"},
    {"familia": "Correa G (IPAC)", "nombre": "Correa G 100x50x15x2.0 mm", "h": 100, "b": 50, "tw": 2.0, "tf": 2.0, "c": 15, "tipo": "G", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Correas estándar para bodegas y galpones"},
    {"familia": "Correa G (IPAC)", "nombre": "Correa G 100x50x15x3.0 mm", "h": 100, "b": 50, "tw": 3.0, "tf": 3.0, "c": 15, "tipo": "G", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Viguetas de entrepiso y correas de luces medias"},
    {"familia": "Correa G (IPAC)", "nombre": "Correa G 125x50x15x2.0 mm", "h": 125, "b": 50, "tw": 2.0, "tf": 2.0, "c": 15, "tipo": "G", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Correas de cubierta industrial de luz media"},
    {"familia": "Correa G (IPAC)", "nombre": "Correa G 125x50x15x3.0 mm", "h": 125, "b": 50, "tw": 3.0, "tf": 3.0, "c": 15, "tipo": "G", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Viguetas de losa colaborante (steel deck)"},
    {"familia": "Correa G (IPAC)", "nombre": "Correa G 150x50x15x2.0 mm", "h": 150, "b": 50, "tw": 2.0, "tf": 2.0, "c": 15, "tipo": "G", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Correas de galpones industriales"},
    {"familia": "Correa G (IPAC)", "nombre": "Correa G 150x50x15x3.0 mm", "h": 150, "b": 50, "tw": 3.0, "tf": 3.0, "c": 15, "tipo": "G", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Vigas secundarias de entrepiso y mezanines"},
    {"familia": "Correa G (IPAC)", "nombre": "Correa G 150x50x15x4.0 mm", "h": 150, "b": 50, "tw": 4.0, "tf": 4.0, "c": 15, "tipo": "G", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Vigas principales en estructuras livianas"},
    {"familia": "Correa G (IPAC)", "nombre": "Correa G 200x50x15x2.0 mm", "h": 200, "b": 50, "tw": 2.0, "tf": 2.0, "c": 15, "tipo": "G", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Correas de cubierta de gran luz entre pórticos"},
    {"familia": "Correa G (IPAC)", "nombre": "Correa G 200x50x15x3.0 mm", "h": 200, "b": 50, "tw": 3.0, "tf": 3.0, "c": 15, "tipo": "G", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Vigas de entrepiso y mezanines comerciales"},
    {"familia": "Correa G (IPAC)", "nombre": "Correa G 200x75x30x5.0 mm", "h": 200, "b": 75, "tw": 5.0, "tf": 5.0, "c": 30, "tipo": "G", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Vigas principales de alta capacidad conformadas en frío"},
    {"familia": "Correa G (IPAC)", "nombre": "Correa G 250x50x25x3.0 mm", "h": 250, "b": 50, "tw": 3.0, "tf": 3.0, "c": 25, "tipo": "G", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Vigas de cubierta y mezanines de luces largas"},
    {"familia": "Correa G (IPAC)", "nombre": "Correa G 300x100x30x4.0 mm", "h": 300, "b": 100, "tw": 4.0, "tf": 4.0, "c": 30, "tipo": "G", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Vigas principales de naves industriales pesadas"},

    # --- 2. CANALES "C" / U ESTRUCTURALES IPAC (NTE INEN 1623 / ASTM A36) ---
    {"familia": "Canal C / U (IPAC)", "nombre": "Canal C 50x25x2.0 mm", "h": 50, "b": 25, "tw": 2.0, "tf": 2.0, "c": 0, "tipo": "U", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Marcos metálicos, bastidores y soportes"},
    {"familia": "Canal C / U (IPAC)", "nombre": "Canal C 80x40x3.0 mm", "h": 80, "b": 40, "tw": 3.0, "tf": 3.0, "c": 0, "tipo": "U", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Viguetas auxiliares, gradas y soportes de maquinaria"},
    {"familia": "Canal C / U (IPAC)", "nombre": "Canal C 100x50x3.0 mm", "h": 100, "b": 50, "tw": 3.0, "tf": 3.0, "c": 0, "tipo": "U", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Vigas de borde de losa y zancas de escalera"},
    {"familia": "Canal C / U (IPAC)", "nombre": "Canal C 125x50x4.0 mm", "h": 125, "b": 50, "tw": 4.0, "tf": 4.0, "c": 0, "tipo": "U", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Vigas de entrepiso y cerramientos industriales"},
    {"familia": "Canal C / U (IPAC)", "nombre": "Canal C 150x50x4.0 mm", "h": 150, "b": 50, "tw": 4.0, "tf": 4.0, "c": 0, "tipo": "U", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Vigas de carga en plataformas y puentes grúa livianos"},
    {"familia": "Canal C / U (IPAC)", "nombre": "Canal C 200x50x4.0 mm", "h": 200, "b": 50, "tw": 4.0, "tf": 4.0, "c": 0, "tipo": "U", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Vigas perimetrales de entrepiso y dinteles"},
    {"familia": "Canal C / U (IPAC)", "nombre": "Canal C 200x80x6.0 mm", "h": 200, "b": 80, "tw": 6.0, "tf": 6.0, "c": 0, "tipo": "U", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Vigas estructurales pesadas y chasis"},
    {"familia": "Canal C / U (IPAC)", "nombre": "Canal C 300x100x8.0 mm", "h": 300, "b": 100, "tw": 8.0, "tf": 8.0, "c": 0, "tipo": "U", "E": 200.0, "fy_mpa": 250.0, "norma": "NTE INEN 1623 / ASTM A36", "uso": "Vigas maestras de alta carga y puentes"},

    # --- 3. TUBOS ESTRUCTURALES CUADRADOS Y RECTANGULARES HSS (IPAC - ASTM A500) ---
    {"familia": "Tubo Estructural HSS (IPAC)", "nombre": "Tubo Cuadrado IPAC 50x50x2.0 mm", "h": 50, "b": 50, "tw": 2.0, "tf": 2.0, "c": 0, "tipo": "HSS", "E": 200.0, "fy_mpa": 315.0, "norma": "ASTM A500 Gr. B / C", "uso": "Cerchas metálicas, columnas livianas y pérgolas"},
    {"familia": "Tubo Estructural HSS (IPAC)", "nombre": "Tubo Cuadrado IPAC 75x75x3.0 mm", "h": 75, "b": 75, "tw": 3.0, "tf": 3.0, "c": 0, "tipo": "HSS", "E": 200.0, "fy_mpa": 315.0, "norma": "ASTM A500 Gr. B / C", "uso": "Columnas y vigas de pórticos livianos"},
    {"familia": "Tubo Estructural HSS (IPAC)", "nombre": "Tubo Cuadrado IPAC 100x100x3.0 mm", "h": 100, "b": 100, "tw": 3.0, "tf": 3.0, "c": 0, "tipo": "HSS", "E": 200.0, "fy_mpa": 315.0, "norma": "ASTM A500 Gr. B / C", "uso": "Columnas estructurales y vigas resistentes a torsión"},
    {"familia": "Tubo Estructural HSS (IPAC)", "nombre": "Tubo Cuadrado IPAC 150x150x4.0 mm", "h": 150, "b": 150, "tw": 4.0, "tf": 4.0, "c": 0, "tipo": "HSS", "E": 200.0, "fy_mpa": 315.0, "norma": "ASTM A500 Gr. B / C", "uso": "Columnas de edificios metálicos y vigas principales"},
    {"familia": "Tubo Estructural HSS (IPAC)", "nombre": "Tubo Rectangular IPAC 80x40x2.0 mm", "h": 80, "b": 40, "tw": 2.0, "tf": 2.0, "c": 0, "tipo": "HSS", "E": 200.0, "fy_mpa": 315.0, "norma": "ASTM A500 Gr. B / C", "uso": "Viguetas de cubierta, pérgolas y cerramientos"},
    {"familia": "Tubo Estructural HSS (IPAC)", "nombre": "Tubo Rectangular IPAC 100x50x3.0 mm", "h": 100, "b": 50, "tw": 3.0, "tf": 3.0, "c": 0, "tipo": "HSS", "E": 200.0, "fy_mpa": 315.0, "norma": "ASTM A500 Gr. B / C", "uso": "Vigas de entrepiso liviano y voladizos"},
    {"familia": "Tubo Estructural HSS (IPAC)", "nombre": "Tubo Rectangular IPAC 150x50x3.0 mm", "h": 150, "b": 50, "tw": 3.0, "tf": 3.0, "c": 0, "tipo": "HSS", "E": 200.0, "fy_mpa": 315.0, "norma": "ASTM A500 Gr. B / C", "uso": "Vigas de luz media en edificaciones residenciales"},
    {"familia": "Tubo Estructural HSS (IPAC)", "nombre": "Tubo Rectangular IPAC 200x100x4.0 mm", "h": 200, "b": 100, "tw": 4.0, "tf": 4.0, "c": 0, "tipo": "HSS", "E": 200.0, "fy_mpa": 315.0, "norma": "ASTM A500 Gr. B / C", "uso": "Vigas principales de pórticos resistentes a momento"},

    # --- 4. VIGAS LAMINADAS IPE / W (COMERCIAL IPAC - ASTM A992 / A36) ---
    {"familia": "Viga Laminada IPE / W (IPAC)", "nombre": "Viga Laminada IPE 120 (120x64 mm)", "h": 120, "b": 64, "tw": 4.4, "tf": 6.3, "c": 0, "tipo": "I", "E": 200.0, "fy_mpa": 250.0, "norma": "ASTM A36 / EN 10034", "uso": "Viguetas de entrepiso y estructuras secundarias"},
    {"familia": "Viga Laminada IPE / W (IPAC)", "nombre": "Viga Laminada IPE 160 (160x82 mm)", "h": 160, "b": 82, "tw": 5.0, "tf": 7.4, "c": 0, "tipo": "I", "E": 200.0, "fy_mpa": 250.0, "norma": "ASTM A36 / EN 10034", "uso": "Vigas secundarias de losas colaborantes"},
    {"familia": "Viga Laminada IPE / W (IPAC)", "nombre": "Viga Laminada IPE 200 (200x100 mm)", "h": 200, "b": 100, "tw": 5.6, "tf": 8.5, "c": 0, "tipo": "I", "E": 200.0, "fy_mpa": 345.0, "norma": "ASTM A992 / EN 10034", "uso": "Vigas principales en edificaciones de varios pisos"},
    {"familia": "Viga Laminada IPE / W (IPAC)", "nombre": "Viga Laminada IPE 240 (240x120 mm)", "h": 240, "b": 120, "tw": 6.2, "tf": 9.8, "c": 0, "tipo": "I", "E": 200.0, "fy_mpa": 345.0, "norma": "ASTM A992 / EN 10034", "uso": "Vigas de carga en pórticos estructurales"},
    {"familia": "Viga Laminada IPE / W (IPAC)", "nombre": "Viga Laminada IPE 300 (300x150 mm)", "h": 300, "b": 150, "tw": 7.1, "tf": 10.7, "c": 0, "tipo": "I", "E": 200.0, "fy_mpa": 345.0, "norma": "ASTM A992 / EN 10034", "uso": "Vigas de gran luz en edificios comerciales e industriales"},
    {"familia": "Viga Laminada IPE / W (IPAC)", "nombre": "Viga Americana W8x18 (207x133 mm)", "h": 207, "b": 133, "tw": 5.8, "tf": 8.4, "c": 0, "tipo": "I", "E": 200.0, "fy_mpa": 345.0, "norma": "ASTM A992 (Gr. 50)", "uso": "Vigas y columnas de pórticos sismorresistentes"},
    {"familia": "Viga Laminada IPE / W (IPAC)", "nombre": "Viga Americana W10x22 (258x146 mm)", "h": 258, "b": 146, "tw": 6.1, "tf": 9.1, "c": 0, "tipo": "I", "E": 200.0, "fy_mpa": 345.0, "norma": "ASTM A992 (Gr. 50)", "uso": "Vigas principales de entrepiso de alta rigidez"},
    {"familia": "Viga Laminada IPE / W (IPAC)", "nombre": "Viga Americana W12x26 (310x165 mm)", "h": 310, "b": 165, "tw": 5.8, "tf": 9.7, "c": 0, "tipo": "I", "E": 200.0, "fy_mpa": 345.0, "norma": "ASTM A992 (Gr. 50)", "uso": "Vigas maestras de luces grandes"},

    # --- 5. HORMIGÓN ARMADO / SECCIÓN MACIZA PERSONALIZADA ---
    {"familia": "Concreto Armado / Personalizada", "nombre": "Viga Concreto Armado 25x45 cm", "h": 450, "b": 250, "tw": 250, "tf": 450, "c": 0, "tipo": "REC", "E": 24.0, "fy_mpa": 24.0, "norma": "ACI 318 / NEC-SE-HM", "uso": "Viga estándar de pórtico de hormigón armado (f'c = 240 kg/cm²)"},
    {"familia": "Concreto Armado / Personalizada", "nombre": "Viga Concreto Armado 30x50 cm", "h": 500, "b": 300, "tw": 300, "tf": 500, "c": 0, "tipo": "REC", "E": 25.0, "fy_mpa": 25.0, "norma": "ACI 318 / NEC-SE-HM", "uso": "Viga principal de entrepiso de concreto reforzado"},
    {"familia": "Concreto Armado / Personalizada", "nombre": "Viga Chata / Banda 40x25 cm", "h": 250, "b": 400, "tw": 400, "tf": 250, "c": 0, "tipo": "REC", "E": 24.0, "fy_mpa": 24.0, "norma": "ACI 318 / NEC-SE-HM", "uso": "Viga banda embebida en losa alivianada"},
]

FACTORES_A_METROS = {
    "Metros (m)": 1.0,
    "Centímetros (cm)": 0.01,
    "Milímetros (mm)": 0.001,
    "Pies (ft)": 0.3048,
    "Pulgadas (in)": 0.0254,
}

SIMBOLO_UNIDAD = {
    "Metros (m)": "m",
    "Centímetros (cm)": "cm",
    "Milímetros (mm)": "mm",
    "Pies (ft)": "ft",
    "Pulgadas (in)": "in",
}


def calcular_propiedades_seccion(tipo_p, b_m, h_m, tw_m, tf_m, c_m):
    """Devuelve (area_m2, I_m4, peso_lineal_kgm) para cualquier geometría del catálogo."""
    if tipo_p == "REC":
        area_m2 = b_m * h_m
        I = (b_m * (h_m**3)) / 12.0
        densidad = 2400.0
    elif tipo_p in ["I", "U"]:
        area_m2 = (b_m * h_m) - ((b_m - tw_m) * (h_m - 2.0 * tf_m))
        I = ((b_m * (h_m**3)) - ((b_m - tw_m) * ((h_m - 2.0 * tf_m) ** 3))) / 12.0
        densidad = 7850.0
    elif tipo_p == "G":
        c_eff = max(0.0, c_m - tf_m)
        area_m2 = (
            (b_m * h_m)
            - ((b_m - tw_m) * (h_m - 2.0 * tf_m))
            + (2.0 * tw_m * c_eff)
        )
        I_c = ((b_m * (h_m**3)) - ((b_m - tw_m) * ((h_m - 2.0 * tf_m) ** 3))) / 12.0
        dist_y = (h_m / 2.0) - tf_m - (c_eff / 2.0)
        I_labios = 2.0 * (
            ((tw_m * (c_eff**3)) / 12.0) + (tw_m * c_eff * (dist_y**2))
        )
        I = I_c + I_labios
        densidad = 7850.0
    else:  # HSS Tubular
        area_m2 = (b_m * h_m) - ((b_m - 2.0 * tw_m) * (h_m - 2.0 * tf_m))
        I = ((b_m * (h_m**3)) - ((b_m - 2.0 * tw_m) * ((h_m - 2.0 * tf_m) ** 3))) / 12.0
        densidad = 7850.0

    peso_lineal_kgm = area_m2 * densidad
    return area_m2, I, peso_lineal_kgm


def evaluar_viga(L, P, x_P, w_total, E_pa, I_m4, h_m):
    """Calcula reacciones, Vmax, Mmax, deflexión máxima (mm) y esfuerzo máximo por flexión (MPa)."""
    Ra = (P * (L - x_P) + w_total * L * (L / 2.0)) / L
    Rb = (P * x_P + w_total * L * (L / 2.0)) / L

    x = np.linspace(0, L, 150)
    V = np.zeros_like(x)
    M = np.zeros_like(x)
    y_deflect = np.zeros_like(x)

    for i, xi in enumerate(x):
        V[i] = Ra - w_total * xi - (P if xi >= x_P else 0.0)
        M[i] = Ra * xi - 0.5 * w_total * (xi**2) - (P * (xi - x_P) if xi >= x_P else 0.0)

        y_w = (w_total * 1000.0 * xi / (24.0 * E_pa * I_m4)) * (L**3 - 2.0 * L * (xi**2) + xi**3)
        if xi <= x_P:
            y_p = (
                (P * 1000.0 * (L - x_P) * xi)
                / (6.0 * E_pa * I_m4 * L)
                * (L**2 - (L - x_P) ** 2 - xi**2)
            )
        else:
            y_p = (
                (P * 1000.0 * x_P * (L - xi))
                / (6.0 * E_pa * I_m4 * L)
                * (L**2 - x_P**2 - (L - xi) ** 2)
            )
        y_deflect[i] = -(y_w + y_p) * 1000.0  # mm

    M_max_knm = float(np.max(np.abs(M)))
    V_max_kn = float(np.max(np.abs(V)))
    deflex_max_mm = float(np.max(np.abs(y_deflect)))
    c_fibra = h_m / 2.0
    sigma_max_mpa = ((M_max_knm * 1000.0) * c_fibra / I_m4) / 1e6

    return Ra, Rb, x, V, M, y_deflect, V_max_kn, M_max_knm, deflex_max_mm, sigma_max_mpa


# ---------------------------------------------------------
# SIDEBAR: BUSCADOR DE CATÁLOGO IPAC + UNIDADES + CARGAS
# ---------------------------------------------------------
st.sidebar.header("🔎 Buscador Catálogo IPAC")

busqueda = st.sidebar.text_input(
    "Buscar perfil por medida, tipo o uso:",
    placeholder="Ej: 150x50, Correa G, IPE, HSS, 200...",
)

familias_disponibles = ["Todas las Familias"] + list(
    dict.fromkeys([p["familia"] for p in CATALOGO_IPAC])
)
familia_filtro = st.sidebar.selectbox(
    "Filtrar por Familia:", options=familias_disponibles, index=0
)

perfiles_filtrados = []
for p in CATALOGO_IPAC:
    coincide_familia = (
        familia_filtro == "Todas las Familias" or p["familia"] == familia_filtro
    )
    texto_busqueda = f"{p['nombre']} {p['familia']} {p['uso']} {p['norma']}".lower()
    coincide_texto = busqueda.strip().lower() in texto_busqueda
    if coincide_familia and coincide_texto:
        perfiles_filtrados.append(p)

if not perfiles_filtrados:
    st.sidebar.warning("No hay coincidencias. Mostrando todo el catálogo.")
    perfiles_filtrados = CATALOGO_IPAC

st.sidebar.caption(f"✅ **{len(perfiles_filtrados)}** perfiles disponibles")

nombres_opciones = [p["nombre"] for p in perfiles_filtrados]
nombre_elegido = st.sidebar.selectbox(
    "Seleccione el Perfil Estructural:", options=nombres_opciones, index=0
)
perfil_actual = next(
    p for p in perfiles_filtrados if p["nombre"] == nombre_elegido
)

permitir_editar = st.sidebar.checkbox(
    "✏️ Personalizar dimensiones manualmente", value=False
)

st.sidebar.markdown("---")
st.sidebar.header("📐 Unidades de Medida")

unidad_L_nombre = st.sidebar.selectbox(
    "Unidad de Longitud (L):",
    options=list(FACTORES_A_METROS.keys()),
    index=0,
)
factor_L = FACTORES_A_METROS[unidad_L_nombre]
simbolo_L = SIMBOLO_UNIDAD[unidad_L_nombre]

val_defecto_L = {
    "Metros (m)": 6.0,
    "Centímetros (cm)": 600.0,
    "Milímetros (mm)": 6000.0,
    "Pies (ft)": 20.0,
    "Pulgadas (in)": 240.0,
}[unidad_L_nombre]

L_input = st.sidebar.number_input(
    f"Longitud de la viga L ({simbolo_L}):",
    min_value=0.01,
    value=val_defecto_L,
    step=1.0 if simbolo_L in ["m", "ft"] else 10.0,
)
L = L_input * factor_L

unidad_sec_nombre = st.sidebar.selectbox(
    "Unidad de Sección Transversal (b, h):",
    options=list(FACTORES_A_METROS.keys()),
    index=1,  # Centímetros (cm) por defecto
)
factor_sec = FACTORES_A_METROS[unidad_sec_nombre]
simbolo_sec = SIMBOLO_UNIDAD[unidad_sec_nombre]

factor_mm_a_unidad = 0.001 / factor_sec
b_default = round(perfil_actual["b"] * factor_mm_a_unidad, 3)
h_default = round(perfil_actual["h"] * factor_mm_a_unidad, 3)
tw_default = round(perfil_actual["tw"] * factor_mm_a_unidad, 4)
tf_default = round(perfil_actual["tf"] * factor_mm_a_unidad, 4)
c_default = round(perfil_actual["c"] * factor_mm_a_unidad, 3)

if permitir_editar:
    col_b, col_h = st.sidebar.columns(2)
    with col_b:
        b_input = st.number_input(
            f"Ancho b ({simbolo_sec}):",
            min_value=0.001,
            value=b_default,
            key=f"b_{nombre_elegido}_{simbolo_sec}",
        )
    with col_h:
        h_input = st.number_input(
            f"Alto h ({simbolo_sec}):",
            min_value=0.001,
            value=h_default,
            key=f"h_{nombre_elegido}_{simbolo_sec}",
        )
    if perfil_actual["tipo"] != "REC":
        col_tw, col_tf = st.sidebar.columns(2)
        with col_tw:
            tw_input = st.number_input(
                f"Esp. Alma tw ({simbolo_sec}):",
                min_value=0.0001,
                value=tw_default,
                key=f"tw_{nombre_elegido}_{simbolo_sec}",
            )
        with col_tf:
            tf_input = st.number_input(
                f"Esp. Ala tf ({simbolo_sec}):",
                min_value=0.0001,
                value=tf_default,
                key=f"tf_{nombre_elegido}_{simbolo_sec}",
            )
    else:
        tw_input, tf_input = b_input, h_input
    c_input = c_default
else:
    b_input = b_default
    h_input = h_default
    tw_input = tw_default
    tf_input = tf_default
    c_input = c_default

# Conversión interna a metros (m)
b_m = b_input * factor_sec
h_m = h_input * factor_sec
tw_m = tw_input * factor_sec
tf_m = tf_input * factor_sec
c_m = c_input * factor_sec

tipo_p = perfil_actual["tipo"]
area_m2, I, peso_lineal_kgm = calcular_propiedades_seccion(
    tipo_p, b_m, h_m, tw_m, tf_m, c_m
)

I_cm4 = I * 1e8
I_in4 = I / (0.0254**4)
area_cm2 = area_m2 * 1e4
peso_barra_6m = peso_lineal_kgm * 6.0

E_gpa = st.sidebar.number_input(
    "Módulo de Elasticidad E (GPa):",
    min_value=1.0,
    value=float(perfil_actual["E"]),
    step=1.0,
    key=f"E_{nombre_elegido}",
)
E = E_gpa * 1e9

st.sidebar.markdown("---")
st.sidebar.header("⚖️ Cargas Aplicadas")

P = st.sidebar.number_input(
    "Carga Puntual P (kN):", min_value=0.0, value=15.0, step=1.0
)
x_P_input = st.sidebar.slider(
    f"Posición de Carga P ({simbolo_L}):",
    min_value=0.0,
    max_value=float(L_input),
    value=float(L_input / 2.0),
)
x_P = x_P_input * factor_L

incluir_peso_propio = st.sidebar.checkbox(
    f"Sumar peso propio del perfil ({peso_lineal_kgm * 9.81 / 1000:.2f} kN/m)",
    value=True,
)
w_usuario = st.sidebar.number_input(
    "Carga Distribuida Externa w (kN/m):", min_value=0.0, value=5.0, step=0.5
)
w = w_usuario + ((peso_lineal_kgm * 9.81 / 1000.0) if incluir_peso_propio else 0.0)

# ---------------------------------------------------------
# CÁLCULO ESTRUCTURAL DEL PERFIL SELECCIONADO
# ---------------------------------------------------------
(
    Ra,
    Rb,
    x,
    V,
    M,
    y_deflect,
    V_max_kn,
    M_max_knm,
    deflexion_max_mm,
    sigma_max_mpa,
) = evaluar_viga(L, P, x_P, w, E, I, h_m)
x_display = x / factor_L
deflexion_adm_mm = (L * 1000.0) / 360.0  # Límite normativo L/360
sigma_adm_mpa = (
    0.60 * perfil_actual["fy_mpa"]
    if tipo_p != "REC"
    else 0.45 * perfil_actual["fy_mpa"]
)

# ---------------------------------------------------------
# FICHA TÉCNICA IPAC Y PLANO DE SECCIÓN TRANSVERSAL
# ---------------------------------------------------------
st.subheader("📚 Ficha Técnica Comercial & Plano de Sección")

col_ficha, col_plano = st.columns([1.35, 1])

with col_ficha:
    st.markdown(
        f"""
        <div class="catalog-card">
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
                <h3 style="margin:0; color:#38bdf8 !important;">{perfil_actual['nombre']}</h3>
                <span class="badge-ipac">{perfil_actual['familia']}</span>
            </div>
            <p style="margin-bottom:6px;"><strong>Norma de Fabricación:</strong> {perfil_actual['norma']} &nbsp;|&nbsp; <strong>Largo Comercial:</strong> 6.00 m / Especial</p>
            <p style="margin-bottom:0; color:#cbd5e1 !important;"><strong>Aplicación Estructural:</strong> {perfil_actual['uso']}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    f1, f2, f3, f4 = st.columns(4)
    f1.metric("Dimensiones (h × b)", f"{h_input:.2f} × {b_input:.2f} {simbolo_sec}")
    f2.metric("Área Sección (A)", f"{area_cm2:.2f} cm²")
    f3.metric(
        "Inercia (Ix)",
        f"{I_cm4:,.1f} cm⁴",
        delta=f"{I_in4:,.2f} in⁴",
        delta_color="off",
    )
    f4.metric(
        "Peso Lineal",
        f"{peso_lineal_kgm:.2f} kg/m",
        delta=f"{peso_barra_6m:.1f} kg (6m)",
        delta_color="off",
    )

with col_plano:
    fig_sec = go.Figure()
    hb = b_input / 2.0
    hh = h_input / 2.0

    if tipo_p == "REC":
        xs = [-hb, hb, hb, -hb, -hb]
        ys = [-hh, -hh, hh, hh, -hh]
        fig_sec.add_trace(
            go.Scatter(
                x=xs,
                y=ys,
                fill="toself",
                fillcolor="rgba(56, 189, 248, 0.35)",
                line=dict(color="#38bdf8", width=3),
            )
        )
    elif tipo_p == "I":
        htw = tw_input / 2.0
        xs = [
            -hb, hb, hb, htw, htw, hb, hb,
            -hb, -hb, -htw, -htw, -hb, -hb,
        ]
        ys = [
            -hh, -hh, -hh + tf_input, -hh + tf_input, hh - tf_input, hh - tf_input, hh,
            hh, hh - tf_input, hh - tf_input, -hh + tf_input, -hh + tf_input, -hh,
        ]
        fig_sec.add_trace(
            go.Scatter(
                x=xs,
                y=ys,
                fill="toself",
                fillcolor="rgba(56, 189, 248, 0.45)",
                line=dict(color="#38bdf8", width=2.5),
            )
        )
    elif tipo_p == "U":
        xs = [-hb, hb, hb, -hb + tw_input, -hb + tw_input, hb, hb, -hb, -hb]
        ys = [-hh, -hh, -hh + tf_input, -hh + tf_input, hh - tf_input, hh - tf_input, hh, hh, -hh]
        fig_sec.add_trace(
            go.Scatter(
                x=xs,
                y=ys,
                fill="toself",
                fillcolor="rgba(56, 189, 248, 0.45)",
                line=dict(color="#38bdf8", width=2.5),
            )
        )
    elif tipo_p == "G":
        xs = [
            -hb, hb, hb, hb - tw_input, hb - tw_input,
            -hb + tw_input, -hb + tw_input,
            hb - tw_input, hb - tw_input, hb, hb, -hb, -hb,
        ]
        ys = [
            -hh, -hh, -hh + c_input, -hh + c_input, -hh + tf_input,
            -hh + tf_input, hh - tf_input,
            hh - tf_input, hh - c_input, hh - c_input, hh, hh, -hh,
        ]
        fig_sec.add_trace(
            go.Scatter(
                x=xs,
                y=ys,
                fill="toself",
                fillcolor="rgba(56, 189, 248, 0.45)",
                line=dict(color="#38bdf8", width=2.5),
            )
        )
    else:  # HSS
        xs_ext = [-hb, hb, hb, -hb, -hb]
        ys_ext = [-hh, -hh, hh, hh, -hh]
        xs_int = [-(hb - tw_input), (hb - tw_input), (hb - tw_input), -(hb - tw_input), -(hb - tw_input)]
        ys_int = [-(hh - tf_input), -(hh - tf_input), (hh - tf_input), (hh - tf_input), -(hh - tf_input)]
        fig_sec.add_trace(
            go.Scatter(
                x=xs_ext,
                y=ys_ext,
                fill="toself",
                fillcolor="rgba(56, 189, 248, 0.45)",
                line=dict(color="#38bdf8", width=2.5),
            )
        )
        fig_sec.add_trace(
            go.Scatter(
                x=xs_int,
                y=ys_int,
                fill="toself",
                fillcolor="#0f172a",
                line=dict(color="#38bdf8", width=2),
            )
        )

    lim_max = max(hb, hh) * 1.35
    fig_sec.add_trace(
        go.Scatter(
            x=[-lim_max * 0.9, lim_max * 0.9],
            y=[0, 0],
            mode="lines",
            line=dict(color="#f43f5e", width=1.2, dash="dashdot"),
        )
    )
    fig_sec.add_trace(
        go.Scatter(
            x=[0, 0],
            y=[-lim_max * 0.9, lim_max * 0.9],
            mode="lines",
            line=dict(color="#10b981", width=1.2, dash="dashdot"),
        )
    )

    fig_sec.update_layout(
        title=dict(text=f"Geometría Transversal ({simbolo_sec})", font=dict(size=14)),
        xaxis=dict(range=[-lim_max, lim_max], showgrid=True, gridcolor="#1e293b", zeroline=False),
        yaxis=dict(
            range=[-lim_max, lim_max],
            showgrid=True,
            gridcolor="#1e293b",
            zeroline=False,
            scaleanchor="x",
            scaleratio=1,
        ),
        paper_bgcolor="#0f172a",
        plot_bgcolor="#0f172a",
        font=dict(color="#f8fafc"),
        height=265,
        margin=dict(l=15, r=15, t=40, b=15),
        showlegend=False,
    )
    st.plotly_chart(fig_sec, width="stretch")

# ---------------------------------------------------------
# RESULTADOS PRINCIPALES
# ---------------------------------------------------------
st.write("---")
st.subheader("📊 Resultados de Reacciones, Esfuerzos y Deflexión")
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Reacción A (Ra)", f"{Ra:.2f} kN")
c2.metric("Reacción B (Rb)", f"{Rb:.2f} kN")
c3.metric("Cortante Máx. |Vmax|", f"{V_max_kn:.2f} kN")
c4.metric(
    "Momento Máx. |Mmax|",
    f"{M_max_knm:.2f} kN.m",
    delta=f"σ = {sigma_max_mpa:.1f} MPa",
    delta_color="normal" if sigma_max_mpa <= sigma_adm_mpa else "inverse",
)
c5.metric(
    "Deflexión Máx.",
    f"{deflexion_max_mm:.2f} mm",
    delta=f"Lím L/360: {deflexion_adm_mm:.1f} mm",
    delta_color="normal" if deflexion_max_mm <= deflexion_adm_mm else "inverse",
)

# ---------------------------------------------------------
# RECOMENDADOR INTELIGENTE DE PERFILES IPAC
# ---------------------------------------------------------
st.write("---")
st.subheader("🎯 Recomendación Inteligente de Perfiles IPAC (Optimización Estructural)")
st.caption(
    f"Evaluación automática del catálogo para L = {L_input:.2f} {simbolo_L}, P = {P:.1f} kN y w externa = {w_usuario:.1f} kN/m bajo criterios de resistencia (σ ≤ 0.60·Fy) y rigidez (Δ ≤ L/360 = {deflexion_adm_mm:.1f} mm)."
)

cumple_deflex_actual = deflexion_max_mm <= deflexion_adm_mm
cumple_esf_actual = sigma_max_mpa <= sigma_adm_mpa

if cumple_deflex_actual and cumple_esf_actual:
    st.success(
        f"✅ **El perfil actual ({perfil_actual['nombre']}) CUMPLE** con los criterios de diseño: "
        f"Deflexión = **{deflexion_max_mm:.2f} mm** (≤ {deflexion_adm_mm:.1f} mm) y Esfuerzo = **{sigma_max_mpa:.1f} MPa** (≤ {sigma_adm_mpa:.1f} MPa)."
    )
else:
    motivos = []
    if not cumple_deflex_actual:
        motivos.append(
            f"excede la flecha admisible L/360 ({deflexion_max_mm:.2f} mm > {deflexion_adm_mm:.1f} mm)"
        )
    if not cumple_esf_actual:
        motivos.append(
            f"supera el esfuerzo admisible ({sigma_max_mpa:.1f} MPa > {sigma_adm_mpa:.1f} MPa)"
        )
    st.warning(
        f"⚠️ **Atención con el perfil actual ({perfil_actual['nombre']}):** {' y '.join(motivos)}. Revisa las alternativas óptimas recomendadas abajo."
    )

candidatos_eval = (
    CATALOGO_IPAC
    if familia_filtro == "Todas las Familias"
    else [p for p in CATALOGO_IPAC if p["familia"] == familia_filtro]
)

recomendados_validos = []
for cand in candidatos_eval:
    b_c = cand["b"] * 0.001
    h_c = cand["h"] * 0.001
    tw_c = cand["tw"] * 0.001
    tf_c = cand["tf"] * 0.001
    c_c = cand["c"] * 0.001

    area_c, I_c, peso_c = calcular_propiedades_seccion(
        cand["tipo"], b_c, h_c, tw_c, tf_c, c_c
    )
    w_cand = w_usuario + ((peso_c * 9.81 / 1000.0) if incluir_peso_propio else 0.0)
    E_cand = cand["E"] * 1e9

    _, _, _, _, _, _, _, M_c, deflex_c, sigma_c = evaluar_viga(
        L, P, x_P, w_cand, E_cand, I_c, h_c
    )
    sig_adm_c = (
        0.60 * cand["fy_mpa"] if cand["tipo"] != "REC" else 0.45 * cand["fy_mpa"]
    )

    if deflex_c <= deflexion_adm_mm and sigma_c <= sig_adm_c:
        ratio_deflex = (deflex_c / deflexion_adm_mm) * 100.0
        ratio_esf = (sigma_c / sig_adm_c) * 100.0
        dc_max = max(ratio_deflex, ratio_esf)
        recomendados_validos.append(
            {
                "perfil": cand,
                "peso_kgm": peso_c,
                "I_cm4": I_c * 1e8,
                "deflex_mm": deflex_c,
                "sigma_mpa": sigma_c,
                "dc_pct": dc_max,
            }
        )

recomendados_validos.sort(key=lambda item: item["peso_kgm"])

if recomendados_validos:
    top_n = recomendados_validos[:3]
    cols_rec = st.columns(len(top_n))
    etiquetas = [
        "🥇 Opción #1 (Más Económica / Liviana)",
        "🥈 Opción #2 (Mayor Rigidez)",
        "🥉 Opción #3 (Alternativa Robusta)",
    ]
    for idx, item in enumerate(top_n):
        p_rec = item["perfil"]
        with cols_rec[idx]:
            st.markdown(
                f"""
                <div class="rec-card">
                    <div style="margin-bottom:8px;">
                        <span class="badge-optimo">{etiquetas[idx]}</span>
                    </div>
                    <h4 style="margin:4px 0 6px 0; color:#38bdf8 !important;">{p_rec['nombre']}</h4>
                    <p style="font-size:13px; color:#94a3b8 !important; margin-bottom:10px;">{p_rec['familia']} • {p_rec['norma']}</p>
                    <p style="font-size:14px; margin-bottom:4px;">⚖️ <strong>Peso:</strong> {item['peso_kgm']:.2f} kg/m</p>
                    <p style="font-size:14px; margin-bottom:4px;">📏 <strong>Inercia Ix:</strong> {item['I_cm4']:,.1f} cm⁴</p>
                    <p style="font-size:14px; margin-bottom:4px;">📉 <strong>Deflexión:</strong> {item['deflex_mm']:.2f} mm (Lím: {deflexion_adm_mm:.1f} mm)</p>
                    <p style="font-size:14px; margin-bottom:0;">🛡️ <strong>Trabajo (D/C):</strong> {item['dc_pct']:.1f}% de capacidad</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
else:
    st.error(
        "🚨 Ningún perfil individual de esta familia soporta las cargas actuales dentro del límite L/360. "
        "Cambia el filtro a **'Todas las Familias'** en el menú izquierdo o reduce la luz $L$."
    )

# ---------------------------------------------------------
# 1. DCL 2D REALISTA (CON CUERPO DE VIGA ANCHO/ALTO)
# ---------------------------------------------------------
st.write("---")
st.subheader("🎥 Diagrama de Cuerpo Libre 2D (Con Canto Real de Viga)")
st.caption(
    f"Perfil aplicado: {perfil_actual['nombre']} | Carga total distribuida w = {w:.2f} kN/m."
)

amp = st.slider(
    "Factor de amplificación visual de deformación:",
    min_value=1.0,
    max_value=20.0,
    value=5.0,
)

h_vis = max(h_m * 40, 8.0)

frames_2d = []
t_steps = np.linspace(0, 2 * np.pi, 25)

for t in t_steps:
    factor = (1 + 0.3 * np.sin(t)) * (amp / 5.0)
    y_mid = y_deflect * factor
    y_top = y_mid + (h_vis / 2)
    y_bot = y_mid - (h_vis / 2)

    x_poly = np.concatenate([x_display, x_display[::-1]])
    y_poly = np.concatenate([y_top, y_bot[::-1]])

    idx_p = int((len(x) - 1) * (x_P / L)) if L > 0 else 0
    y_p_top = y_top[idx_p]

    frame_data = [
        go.Scatter(
            x=x_poly,
            y=y_poly,
            fill="toself",
            fillcolor="rgba(56, 189, 248, 0.35)",
            line=dict(color="#38bdf8", width=2.5),
            name=f"{perfil_actual['nombre']}",
        ),
        go.Scatter(
            x=x_display,
            y=y_mid,
            mode="lines",
            line=dict(color="#f8fafc", width=1, dash="dash"),
            name="Eje Neutro",
        ),
        go.Scatter(
            x=[0],
            y=[y_bot[0] - 2],
            mode="markers+text",
            marker=dict(symbol="triangle-up", size=18, color="#10b981"),
            text=[f"Apoyo A<br>Ra={Ra:.1f}kN"],
            textposition="bottom center",
            name="Apoyo A",
        ),
        go.Scatter(
            x=[L_input],
            y=[y_bot[-1] - 2],
            mode="markers+text",
            marker=dict(symbol="circle", size=16, color="#10b981"),
            text=[f"Apoyo B<br>Rb={Rb:.1f}kN"],
            textposition="bottom center",
            name="Apoyo B",
        ),
        go.Scatter(
            x=[x_P_input, x_P_input],
            y=[y_p_top + 15, y_p_top],
            mode="lines+markers+text",
            line=dict(color="#f43f5e", width=4),
            marker=dict(symbol="arrow-down", size=14, color="#f43f5e"),
            text=[f"P={P}kN", ""],
            textposition="top center",
            name="Carga Puntual P",
        ),
    ]
    frames_2d.append(go.Frame(data=frame_data))

y_min_2d = np.min(y_deflect) * (amp / 3.0) - h_vis - 15
y_max_2d = h_vis + 25
margen_x = L_input * 0.1

fig_2d = go.Figure(
    data=frames_2d[0].data,
    layout=go.Layout(
        xaxis=dict(
            range=[-margen_x, L_input + margen_x],
            title=f"Longitud de la Viga x ({simbolo_L})",
            gridcolor="#1e293b",
        ),
        yaxis=dict(
            range=[y_min_2d, y_max_2d],
            title="Deflexión y Canto Visual (mm)",
            gridcolor="#1e293b",
        ),
        paper_bgcolor="#0f172a",
        plot_bgcolor="#0f172a",
        font=dict(color="#f8fafc"),
        updatemenus=[
            dict(
                type="buttons",
                showactive=False,
                bgcolor="#1e293b",
                font=dict(color="#f8fafc"),
                buttons=[
                    dict(
                        label="▶️ Simular Movimiento 2D",
                        method="animate",
                        args=[
                            None,
                            dict(
                                frame=dict(duration=45, redraw=True),
                                fromcurrent=True,
                            ),
                        ],
                    ),
                    dict(
                        label="⏸️ Pausar",
                        method="animate",
                        args=[
                            [None],
                            dict(
                                frame=dict(duration=0, redraw=False),
                                mode="immediate",
                            ),
                        ],
                    ),
                ],
            )
        ],
    ),
    frames=frames_2d,
)

st.plotly_chart(fig_2d, width="stretch")

# ---------------------------------------------------------
# 2. MODELO ESTRUCTURAL 3D EN MOVIMIENTO (COLORES ORIGINALES)
# ---------------------------------------------------------
st.write("---")
st.subheader("🧊 Modelo Estructural 3D en Movimiento")
st.caption(
    "Visualización volumétrica tridimensional de la viga con degradado de esfuerzos/flexión."
)

x_3d = np.linspace(0, L, 50)
x_3d_disp = x_3d / factor_L
y_def_3d = np.interp(x_3d, x, y_deflect) / 1000.0
escala_3d = amp * 5.0


def build_3d_beam_traces(scale_mult):
    z_center = y_def_3d * escala_3d * scale_mult
    z_top = z_center + (h_m / 2.0)
    z_bot = z_center - (h_m / 2.0)

    y_vals = np.array([-b_m / 2.0, b_m / 2.0]) / factor_sec
    X_mesh, Y_mesh = np.meshgrid(x_3d_disp, y_vals)

    Z_top = np.tile(z_top / factor_sec, (2, 1))
    Z_bot = np.tile(z_bot / factor_sec, (2, 1))

    color_gradiente = np.tile(np.abs(y_def_3d), (2, 1))

    X_side = np.vstack([x_3d_disp, x_3d_disp])
    Z_side = np.vstack([z_bot / factor_sec, z_top / factor_sec])
    Y_front = np.full_like(X_side, (-b_m / 2.0) / factor_sec)
    Y_back = np.full_like(X_side, (b_m / 2.0) / factor_sec)

    return [
        go.Surface(
            x=X_mesh,
            y=Y_mesh,
            z=Z_top,
            surfacecolor=color_gradiente,
            colorscale="Turbo",
            showscale=False,
            name="Cara Superior",
        ),
        go.Surface(
            x=X_mesh,
            y=Y_mesh,
            z=Z_bot,
            colorscale=[[0, "#0284c7"], [1, "#38bdf8"]],
            showscale=False,
            name="Cara Inferior",
        ),
        go.Surface(
            x=X_side,
            y=Y_front,
            z=Z_side,
            colorscale=[[0, "#0369a1"], [1, "#0ea5e9"]],
            showscale=False,
            name="Lateral Frontal",
        ),
        go.Surface(
            x=X_side,
            y=Y_back,
            z=Z_side,
            colorscale=[[0, "#0369a1"], [1, "#0ea5e9"]],
            showscale=False,
            name="Lateral Trasero",
        ),
    ]


frames_3d = []
for t in np.linspace(0, 2 * np.pi, 20):
    mult = 1.0 + 0.35 * np.sin(t)
    frames_3d.append(go.Frame(data=build_3d_beam_traces(mult)))

z_limit_m = max(h_m * 2.5, np.max(np.abs(y_def_3d)) * escala_3d * 1.6 + h_m)
z_limit_disp = z_limit_m / factor_sec
y_limit_disp = max(b_m * 2, 0.5) / factor_sec

fig_3d = go.Figure(
    data=build_3d_beam_traces(1.0),
    layout=go.Layout(
        scene=dict(
            xaxis=dict(
                title=f"Longitud L ({simbolo_L})",
                range=[0, L_input],
                gridcolor="#334155",
            ),
            yaxis=dict(
                title=f"Ancho b ({simbolo_sec})",
                range=[-y_limit_disp, y_limit_disp],
                gridcolor="#334155",
            ),
            zaxis=dict(
                title=f"Alto h / Flexión ({simbolo_sec})",
                range=[-z_limit_disp, z_limit_disp],
                gridcolor="#334155",
            ),
            aspectmode="manual",
            aspectratio=dict(x=2.5, y=0.6, z=0.8),
            bgcolor="#0f172a",
        ),
        paper_bgcolor="#0f172a",
        font=dict(color="#f8fafc"),
        height=550,
        updatemenus=[
            dict(
                type="buttons",
                showactive=False,
                bgcolor="#1e293b",
                font=dict(color="#f8fafc"),
                buttons=[
                    dict(
                        label="▶️ Animar Estructura 3D",
                        method="animate",
                        args=[
                            None,
                            dict(
                                frame=dict(duration=60, redraw=True),
                                fromcurrent=True,
                            ),
                        ],
                    ),
                    dict(
                        label="⏸️ Pausar 3D",
                        method="animate",
                        args=[
                            [None],
                            dict(
                                frame=dict(duration=0, redraw=False),
                                mode="immediate",
                            ),
                        ],
                    ),
                ],
            )
        ],
    ),
    frames=frames_3d,
)

st.plotly_chart(fig_3d, width="stretch")

# ---------------------------------------------------------
# 3. DIAGRAMAS DE ESFUERZOS INTERNOS (V y M)
# ---------------------------------------------------------
st.write("---")
st.subheader("📈 Diagramas de Esfuerzos Internos (V & M)")

col_v, col_m = st.columns(2)

with col_v:
    fig_v = go.Figure()
    fig_v.add_trace(
        go.Scatter(
            x=x_display,
            y=V,
            fill="tozeroy",
            fillcolor="rgba(56, 189, 248, 0.25)",
            line=dict(color="#38bdf8", width=3),
            name="Cortante V(x)",
        )
    )
    fig_v.update_layout(
        title="Diagrama de Fuerza Cortante (V)",
        xaxis_title=f"Longitud x ({simbolo_L})",
        yaxis_title="Cortante V (kN)",
        paper_bgcolor="#0f172a",
        plot_bgcolor="#0f172a",
        font=dict(color="#f8fafc"),
        xaxis=dict(gridcolor="#1e293b"),
        yaxis=dict(gridcolor="#1e293b"),
    )
    st.plotly_chart(fig_v, width="stretch")

with col_m:
    fig_m = go.Figure()
    fig_m.add_trace(
        go.Scatter(
            x=x_display,
            y=M,
            fill="tozeroy",
            fillcolor="rgba(244, 63, 94, 0.25)",
            line=dict(color="#f43f5e", width=3),
            name="Momento M(x)",
        )
    )
    fig_m.update_layout(
        title="Diagrama de Momento Flector (M)",
        xaxis_title=f"Longitud x ({simbolo_L})",
        yaxis_title="Momento M (kN.m)",
        paper_bgcolor="#0f172a",
        plot_bgcolor="#0f172a",
        font=dict(color="#f8fafc"),
        xaxis=dict(gridcolor="#1e293b"),
        yaxis=dict(gridcolor="#1e293b"),
    )
    st.plotly_chart(fig_m, width="stretch")

# ---------------------------------------------------------
# 4. TABLA EXPLORADORA COMPLETA DEL CATÁLOGO IPAC FILTRADO
# ---------------------------------------------------------
with st.expander("📋 Ver Tabla Completa de Perfiles IPAC Filtrados"):
    filas_tabla = []
    for p in perfiles_filtrados:
        filas_tabla.append(
            {
                "Perfil Comercial": p["nombre"],
                "Familia": p["familia"],
                "Alto h (mm)": p["h"],
                "Ancho b (mm)": p["b"],
                "Espesor tw (mm)": p["tw"],
                "Norma": p["norma"],
                "Aplicación": p["uso"],
            }
        )
    st.dataframe(filas_tabla, width="stretch")