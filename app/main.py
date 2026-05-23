
from fastapi import FastAPI

app = FastAPI(

    title="Observatorio TI Colombia",

    description="""
# Plataforma de Inteligencia Empresarial TI

API para consolidación, análisis y trazabilidad histórica
de empresas del sector TI colombiano.

## Funcionalidades

- Consolidación multifuente
- Históricos empresariales
- Rankings sectoriales
- Score de confiabilidad
- Segmentación geográfica
- Simulación de scraping empresarial

## Fuentes proyectadas

- RUES
- Supersociedades
- DIAN
- DANE
- Cámaras de Comercio
""",

    version="1.0.0",

    contact={
        "name": "Equipo Observatorio TI",
        "email": "demo@observatorioti.com"
    },

    license_info={
        "name": "Demo Académica"
    }
)

# =========================================================
# BASE DEMO
# =========================================================

empresas = [

    {
        "nit": "900123456",
        "empresa": "Softline SAS",
        "sector": "Tecnologías de la Información",
        "ciiu": "6201",
        "empleados": 37,
        "ingresos": 500000000,
        "ciudad": "Medellín",
        "fuente_principal": "Supersociedades",
        "score_confiabilidad": 95
    },

    {
        "nit": "901222333",
        "empresa": "CloudSync Colombia",
        "sector": "Cloud Computing",
        "ciiu": "6202",
        "empleados": 52,
        "ingresos": 900000000,
        "ciudad": "Bogotá",
        "fuente_principal": "RUES",
        "score_confiabilidad": 82
    },

    {
        "nit": "800555777",
        "empresa": "DataVision Analytics",
        "sector": "Analítica de Datos",
        "ciiu": "6201",
        "empleados": 24,
        "ingresos": 300000000,
        "ciudad": "Medellín",
        "fuente_principal": "DANE",
        "score_confiabilidad": 60
    },

    {
        "nit": "811999444",
        "empresa": "CyberShield SAS",
        "sector": "Ciberseguridad",
        "ciiu": "6209",
        "empleados": 80,
        "ingresos": 1200000000,
        "ciudad": "Cali",
        "fuente_principal": "Supersociedades",
        "score_confiabilidad": 97
    }

]

# =========================================================
# HOME
# =========================================================

@app.get(

    "/",

    tags=["Sistema"],

    summary="Estado del sistema",

    description="Permite validar el estado operativo del observatorio TI."
)
def home():

    return {
        "mensaje": "Observatorio TI funcionando"
    }

# =========================================================
# TODAS LAS EMPRESAS
# =========================================================

@app.get(

    "/empresas",

    tags=["Empresas"],

    summary="Consultar empresas TI",

    description="""
Obtiene el listado general de empresas
registradas dentro del observatorio TI.
"""
)
def obtener_empresas():

    return empresas

# =========================================================
# EMPRESA POR NIT
# =========================================================

@app.get(

    "/empresa/{nit}",

    tags=["Empresas"],

    summary="Consultar empresa por NIT",

    description="""
Permite consolidar información empresarial
utilizando el NIT como identificador único.
"""
)
def obtener_empresa(nit: str):

    for empresa in empresas:

        if empresa["nit"] == nit:

            return empresa

    return {
        "error": "Empresa no encontrada"
    }

# =========================================================
# FILTRO POR CIUDAD
# =========================================================

@app.get(

    "/empresas/ciudad/{ciudad}",

    tags=["Filtros"],

    summary="Filtrar empresas por ciudad",

    description="""
Permite segmentar empresas TI
según ubicación geográfica.
"""
)
def empresas_por_ciudad(ciudad: str):

    resultado = []

    for empresa in empresas:

        if empresa["ciudad"].lower() == ciudad.lower():

            resultado.append(empresa)

    return resultado

# =========================================================
# FILTRO POR SCORE
# =========================================================

@app.get(

    "/empresas/score/{score}",

    tags=["Confiabilidad"],

    summary="Filtrar empresas por score",

    description="""
Obtiene empresas con niveles mínimos
de confiabilidad.
"""
)
def empresas_por_score(score: int):

    resultado = []

    for empresa in empresas:

        if empresa["score_confiabilidad"] >= score:

            resultado.append(empresa)

    return resultado

# =========================================================
# HISTORICO
# =========================================================

@app.get(

    "/empresa/{nit}/historico",

    tags=["Históricos"],

    summary="Consultar histórico empresarial",

    description="""
Obtiene evolución histórica de empleados
e ingresos de una empresa.
"""
)
def historico_empresa(nit: str):

    return [

        {
            "anio": 2022,
            "empleados": 12,
            "ingresos": 120000000
        },

        {
            "anio": 2023,
            "empleados": 20,
            "ingresos": 240000000
        },

        {
            "anio": 2024,
            "empleados": 31,
            "ingresos": 390000000
        },

        {
            "anio": 2025,
            "empleados": 37,
            "ingresos": 500000000
        }
    ]

# =========================================================
# COMPARACION DE FUENTES
# =========================================================

@app.get(

    "/empresa/{nit}/fuentes",

    tags=["Confiabilidad"],

    summary="Comparar fuentes empresariales",

    description="""
Permite validar consistencia y confiabilidad
de información empresarial entre múltiples fuentes.
"""
)
def fuentes_empresa(nit: str):

    return [

        {
            "fuente": "Supersociedades",
            "empleados": 37,
            "score": 95,
            "nivel": "ALTA"
        },

        {
            "fuente": "RUES",
            "empleados": 35,
            "score": 80,
            "nivel": "MEDIA"
        },

        {
            "fuente": "DANE",
            "empleados": 25,
            "score": 60,
            "nivel": "BAJA"
        }
    ]

# =========================================================
# RANKING
# =========================================================

@app.get(

    "/ranking/empresas",

    tags=["Analítica"],

    summary="Ranking empresarial TI",

    description="""
Genera ranking empresarial según ingresos
y relevancia sectorial.
"""
)
def ranking_empresas():

    ranking = sorted(
        empresas,
        key=lambda x: x["ingresos"],
        reverse=True
    )

    return ranking

# =========================================================
# ESTADISTICAS TI
# =========================================================

@app.get(

    "/estadisticas/ti",

    tags=["Analítica"],

    summary="Indicadores sectoriales TI",

    description="""
Obtiene indicadores consolidados
del ecosistema TI colombiano.
"""
)
def estadisticas_ti():

    total_empresas = len(empresas)

    total_empleados = sum(
        empresa["empleados"]
        for empresa in empresas
    )

    total_ingresos = sum(
        empresa["ingresos"]
        for empresa in empresas
    )

    return {

        "total_empresas": total_empresas,
        "total_empleados": total_empleados,
        "total_ingresos": total_ingresos
    }

# =========================================================
# FAKE SCRAPING
# =========================================================

@app.post(

    "/scraping/{nit}",

    tags=["Integraciones"],

    summary="Ejecutar scraping empresarial",

    description="""
Simula extracción automática de información
empresarial desde fuentes públicas.
"""
)
def fake_scraping(nit: str):

    return {

        "mensaje": "Scraping ejecutado correctamente",

        "empresa": {

            "nit": nit,
            "empresa": "Nueva Empresa TI",
            "sector": "Tecnologías de la Información",
            "empleados": 42,
            "ingresos": 700000000,
            "fuente": "RUES",
            "score_confiabilidad": 85
        }
    }