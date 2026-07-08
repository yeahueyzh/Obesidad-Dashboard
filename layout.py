import pandas as pd
from dash import html, dcc

from graphs import load_obesity_data
from map_utils import create_panama_map, create_population_treemap, get_map_summary

PAGE_STYLE = {
    "width": "90%",
    "margin": "auto",
    "fontFamily": "Arial",
    "backgroundColor": "#f4f7fb",
    "padding": "20px",
}

CARD_STYLE = {
    "backgroundColor": "white",
    "padding": "25px",
    "borderRadius": "15px",
    "boxShadow": "0 4px 12px rgba(0,0,0,0.08)",
    "marginBottom": "25px",
}

INPUT_STYLE = {
    "width": "100%",
    "padding": "10px",
    "borderRadius": "8px",
    "border": "1px solid #ccc",
}

BUTTON_STYLE = {
    "backgroundColor": "#2980b9",
    "color": "white",
    "border": "none",
    "padding": "14px 25px",
    "fontSize": "17px",
    "borderRadius": "10px",
    "cursor": "pointer",
    "width": "100%",
}

KPI_STYLE = {
    "backgroundColor": "#f8fbff",
    "padding": "18px",
    "borderRadius": "12px",
    "boxShadow": "0 2px 8px rgba(0,0,0,0.05)",
    "textAlign": "center",
    "flex": "1",
    "minWidth": "180px",
}


def card(children):
    return html.Div(children, style=CARD_STYLE)


def field(label, component, help_text=None):
    return html.Div(
        [
            html.Label(label, style={"fontWeight": "bold", "display": "block", "marginBottom": "6px"}),
            component,
            html.Small(help_text, style={"color": "#666"}) if help_text else None,
        ],
        style={"marginBottom": "18px"},
    )


def kpi_card(icon, title, value):
    return html.Div(
        [
            html.Div(icon, style={"fontSize": "28px"}),
            html.Div(title, style={"color": "#666", "fontSize": "14px", "marginTop": "5px"}),
            html.H3(value, style={"margin": "8px 0 0 0", "color": "#2c3e50"}),
        ],
        style=KPI_STYLE,
    )


def personal_fields(prefix, include_weight=True):
    fields = [
        field(
            "Género",
            dcc.Dropdown(
                id=f"{prefix}-gender",
                options=[
                    {"label": "Femenino", "value": 0},
                    {"label": "Masculino", "value": 1},
                ],
                value=0,
            ),
        ),
        field("Edad", dcc.Input(id=f"{prefix}-age", type="number", value=25, style=INPUT_STYLE)),
        field(
            "Altura",
            dcc.Input(id=f"{prefix}-height", type="number", value=1.70, step=0.01, style=INPUT_STYLE),
            "Ingrese la altura en metros. Ejemplo: 1.70",
        ),
    ]

    if include_weight:
        fields.append(
            field(
                "Peso actual",
                dcc.Input(id=f"{prefix}-weight", type="number", value=70, step=0.1, style=INPUT_STYLE),
                "Ingrese el peso en kilogramos. Ejemplo: 70",
            )
        )

    return fields


def lifestyle_fields(prefix):
    return [
        html.H3("Hábitos alimenticios"),
        field(
            "Historial familiar de sobrepeso",
            dcc.Dropdown(
                id=f"{prefix}-family",
                options=[{"label": "No", "value": 0}, {"label": "Sí", "value": 1}],
                value=1,
            ),
        ),
        field(
            "Consumo frecuente de comida alta en calorías",
            dcc.Dropdown(
                id=f"{prefix}-favc",
                options=[{"label": "No", "value": 0}, {"label": "Sí", "value": 1}],
                value=1,
            ),
        ),
        field(
            "Frecuencia de consumo de vegetales",
            dcc.Dropdown(
                id=f"{prefix}-fcvc",
                options=[
                    {"label": "Casi nunca", "value": 1},
                    {"label": "Algunas veces", "value": 2},
                    {"label": "Frecuentemente", "value": 3},
                ],
                value=2,
            ),
            "Escala del dataset: 1 = bajo, 2 = medio, 3 = alto.",
        ),
        field(
            "Número de comidas principales por día",
            dcc.Input(id=f"{prefix}-ncp", type="number", value=3, step=0.1, style=INPUT_STYLE),
        ),
        field(
            "Frecuencia con la que come entre comidas",
            dcc.Dropdown(
                id=f"{prefix}-caec",
                options=[
                    {"label": "No", "value": 0},
                    {"label": "A veces", "value": 1},
                    {"label": "Frecuentemente", "value": 2},
                    {"label": "Siempre", "value": 3},
                ],
                value=1,
            ),
        ),
        field(
            "Consumo diario de agua",
            dcc.Dropdown(
                id=f"{prefix}-ch2o",
                options=[
                    {"label": "Bajo: menos de 1 litro al día", "value": 1},
                    {"label": "Medio: entre 1 y 2 litros al día", "value": 2},
                    {"label": "Alto: más de 2 litros al día", "value": 3},
                ],
                value=2,
            ),
        ),
        field(
            "Consumo de alcohol",
            dcc.Dropdown(
                id=f"{prefix}-calc",
                options=[
                    {"label": "No", "value": 0},
                    {"label": "A veces", "value": 1},
                    {"label": "Frecuentemente", "value": 2},
                    {"label": "Siempre", "value": 3},
                ],
                value=1,
            ),
        ),
        html.Hr(),
        html.H3("Estilo de vida"),
        field(
            "Fuma",
            dcc.Dropdown(
                id=f"{prefix}-smoke",
                options=[{"label": "No", "value": 0}, {"label": "Sí", "value": 1}],
                value=0,
            ),
        ),
        field(
            "Monitorea las calorías que consume",
            dcc.Dropdown(
                id=f"{prefix}-scc",
                options=[{"label": "No", "value": 0}, {"label": "Sí", "value": 1}],
                value=0,
            ),
        ),
        field(
            "Nivel de actividad física semanal",
            dcc.Dropdown(
                id=f"{prefix}-faf",
                options=[
                    {"label": "Ninguna actividad física", "value": 0},
                    {"label": "Baja actividad física", "value": 1},
                    {"label": "Actividad física moderada", "value": 2},
                    {"label": "Alta actividad física", "value": 3},
                ],
                value=1,
            ),
            "Escala del dataset: 0 = ninguna, 1 = baja, 2 = moderada, 3 = alta.",
        ),
        field(
            "Tiempo diario frente a pantallas",
            dcc.Dropdown(
                id=f"{prefix}-tue",
                options=[
                    {"label": "Muy poco", "value": 0},
                    {"label": "Poco", "value": 1},
                    {"label": "Moderado", "value": 2},
                    {"label": "Mucho", "value": 3},
                ],
                value=1,
            ),
            "Incluye celular, computadora, televisión o videojuegos.",
        ),
        field(
            "Medio de transporte habitual",
            dcc.Dropdown(
                id=f"{prefix}-mtrans",
                options=[
                    {"label": "Automóvil", "value": "Automobile"},
                    {"label": "Bicicleta", "value": "Bike"},
                    {"label": "Motocicleta", "value": "Motorbike"},
                    {"label": "Transporte público", "value": "Public_Transportation"},
                    {"label": "Caminando", "value": "Walking"},
                ],
                value="Public_Transportation",
            ),
        ),
    ]


def create_layout():
    df = load_obesity_data()
    obesity_options = [{"label": "Todos", "value": "Todos"}] + [
        {"label": str(o), "value": o} for o in sorted(df["NObeyesdad"].dropna().unique())
    ]

    summary = get_map_summary()

    return html.Div(
        [
            html.Div(
                [
                    html.H1("Predicción de Niveles de Obesidad", style={"textAlign": "center", "marginBottom": "5px", "color": "#2c3e50"}),
                    html.P(
                        "Aplicación de Machine Learning para analizar datos de obesidad, predecir el nivel de obesidad, estimar el peso corporal y visualizar datos sociodemográficos de Panamá.",
                        style={"textAlign": "center", "color": "#666", "fontSize": "17px"},
                    ),
                ],
                style={"padding": "30px"},
            ),
            dcc.Tabs(
                [
                    dcc.Tab(
                        label="📊 Análisis visual",
                        children=[
                            card(
                                [
                                    html.H2("Análisis visual del dataset"),
                                    field(
                                        "Filtrar por género",
                                        dcc.Dropdown(
                                            id="gender-filter",
                                            options=[
                                                {"label": "Todos", "value": "Todos"},
                                                {"label": "Femenino", "value": 0},
                                                {"label": "Masculino", "value": 1},
                                            ],
                                            value="Todos",
                                        ),
                                    ),
                                    field("Filtrar por nivel de obesidad", dcc.Dropdown(id="obesity-filter", options=obesity_options, value="Todos")),
                                    dcc.Graph(id="graph-obesity"),
                                    dcc.Graph(id="graph-gender"),
                                    dcc.Graph(id="graph-activity"),
                                    dcc.Graph(id="graph-water"),
                                    dcc.Graph(id="graph-age"),
                                    html.Hr(),
                                    html.H2("Matriz de correlación"),
                                    html.P(
                                        "Esta gráfica muestra la relación entre las variables numéricas del dataset.",
                                        style={"color": "#666"},
                                    ),
                                    dcc.Graph(id="graph-correlation"),
                                ]
                            )
                        ],
                    ),
                    dcc.Tab(
                        label="🧠 Clasificación de obesidad",
                        children=[
                            card(
                                [
                                    html.H2("Predicción del nivel de obesidad"),
                                    html.P("Este modelo utiliza los datos personales, hábitos alimenticios y estilo de vida para predecir el nivel de obesidad.", style={"color": "#666"}),
                                    html.H3("Información personal"),
                                    *personal_fields("clf", include_weight=True),
                                    html.Hr(),
                                    *lifestyle_fields("clf"),
                                    html.Button("Predecir nivel de obesidad", id="btn-classifier", n_clicks=0, style=BUTTON_STYLE),
                                    html.Div(
                                        html.H2(id="classifier-output", style={"color": "#2980b9"}),
                                        style={"textAlign": "center", "marginTop": "25px", "backgroundColor": "#eef7ff", "padding": "20px", "borderRadius": "12px"},
                                    ),
                                ]
                            )
                        ],
                    ),
                    dcc.Tab(
                        label="⚖️ Regresión de peso",
                        children=[
                            card(
                                [
                                    html.H2("Estimación del peso corporal"),
                                    html.P(
                                        "Este modelo de regresión estima el peso corporal a partir de las características personales y hábitos del usuario. En esta pestaña no se solicita el peso, porque justamente es el valor que el modelo va a predecir.",
                                        style={"color": "#666"},
                                    ),
                                    html.H3("Información personal"),
                                    *personal_fields("reg", include_weight=False),
                                    html.Hr(),
                                    *lifestyle_fields("reg"),
                                    html.Button("Estimar peso corporal", id="btn-regressor", n_clicks=0, style=BUTTON_STYLE),
                                    html.Div(
                                        html.H2(id="regressor-output", style={"color": "#27ae60"}),
                                        style={"textAlign": "center", "marginTop": "25px", "backgroundColor": "#eefaf1", "padding": "20px", "borderRadius": "12px"},
                                    ),
                                ]
                            )
                        ],
                    ),
                    dcc.Tab(
                        label="🗺️ Panamá en cifras",
                        children=[
                            card(
                                [
                                    html.H2("Mapa interactivo de Panamá"),
                                    html.P(
                                        "Visualización de población total por distrito, usando datos del INEC y límites administrativos de geoBoundaries.",
                                        style={"color": "#666"},
                                    ),
                                    html.Div(
                                        [
                                            kpi_card("👥", "Población total", f"{summary['total_population']:,}"),
                                            kpi_card("🏙️", "Distritos", f"{summary['districts_count']:,}"),
                                            kpi_card("📍", "Provincia más poblada", summary["top_province"]),
                                            kpi_card("⭐", "Distrito más poblado", summary["top_district"]),
                                        ],
                                        style={"display": "flex", "gap": "15px", "flexWrap": "wrap", "marginBottom": "25px"},
                                    ),
                                    dcc.Graph(id="panama-map", figure=create_panama_map()),
                                    html.Hr(),
                                    html.H2("Treemap de población"),
                                    html.P("El tamaño de cada rectángulo representa la población total agrupada por provincia y distrito.", style={"color": "#666"}),
                                    dcc.Graph(id="population-treemap", figure=create_population_treemap()),
                                ]
                            )
                        ],
                    ),
                ]
            ),
        ],
        style=PAGE_STYLE,
    )
