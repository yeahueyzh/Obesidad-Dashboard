import pandas as pd
import plotly.express as px

DATASET_PATH = "ObesityDataSet_CLEAN.csv"

COLUMN_LABELS = {
    "Gender": "Género",
    "Age": "Edad",
    "Height": "Altura",
    "Weight": "Peso",
    "BMI": "IMC",
    "family_history_with_overweight": "Historial familiar",
    "FAVC": "Comida alta en calorías",
    "FCVC": "Vegetales",
    "NCP": "Comidas principales",
    "CAEC": "Come entre comidas",
    "SMOKE": "Fuma",
    "CH2O": "Agua",
    "SCC": "Monitorea calorías",
    "FAF": "Actividad física",
    "TUE": "Tiempo en pantallas",
    "CALC": "Alcohol",
}

GENDER_LABELS = {0: "Femenino", 1: "Masculino", "0": "Femenino", "1": "Masculino"}


def load_obesity_data():
    return pd.read_csv(DATASET_PATH)


def make_display_df(df):
    display_df = df.copy()
    if "Gender" in display_df.columns:
        display_df["Género"] = display_df["Gender"].map(GENDER_LABELS).fillna(display_df["Gender"].astype(str))
    return display_df


def create_empty_figure(title="Sin datos"):
    fig = px.scatter(title=title)
    fig.update_layout(template="plotly_white")
    return fig


def create_visual_figures(selected_gender, selected_obesity):
    df = load_obesity_data()
    filtered_df = df.copy()

    if selected_gender != "Todos":
        filtered_df = filtered_df[filtered_df["Gender"] == selected_gender]

    if selected_obesity != "Todos":
        filtered_df = filtered_df[filtered_df["NObeyesdad"] == selected_obesity]

    if filtered_df.empty:
        empty = create_empty_figure("No hay datos para los filtros seleccionados")
        return empty, empty, empty, empty, empty, empty

    display_df = make_display_df(filtered_df)

    fig1 = px.histogram(
        display_df,
        x="NObeyesdad",
        title="Distribución de niveles de obesidad",
        labels={"NObeyesdad": "Nivel de obesidad", "count": "Cantidad"},
    )

    fig2 = px.histogram(
        display_df,
        x="Género",
        color="NObeyesdad",
        barmode="group",
        title="Niveles de obesidad por género",
        labels={"Género": "Género", "NObeyesdad": "Nivel de obesidad", "count": "Cantidad"},
    )

    fig3 = px.box(
        display_df,
        x="NObeyesdad",
        y="FAF",
        title="Actividad física según nivel de obesidad",
        labels={"NObeyesdad": "Nivel de obesidad", "FAF": "Actividad física"},
    )

    fig4 = px.box(
        display_df,
        x="NObeyesdad",
        y="CH2O",
        title="Consumo de agua según nivel de obesidad",
        labels={"NObeyesdad": "Nivel de obesidad", "CH2O": "Consumo de agua"},
    )

    fig5 = px.box(
        display_df,
        x="NObeyesdad",
        y="Age",
        title="Edad según nivel de obesidad",
        labels={"NObeyesdad": "Nivel de obesidad", "Age": "Edad"},
    )

    numeric_df = filtered_df.select_dtypes(include=["int64", "float64"]).rename(columns=COLUMN_LABELS)
    corr = numeric_df.corr(numeric_only=True)

    fig_corr = px.imshow(
        corr,
        text_auto=".2f",
        title="Matriz de correlación entre variables numéricas",
        aspect="auto",
        color_continuous_scale="RdBu",
        zmin=-1,
        zmax=1,
    )
    fig_corr.update_layout(height=750, xaxis_title="Variables", yaxis_title="Variables")

    for fig in [fig1, fig2, fig3, fig4, fig5, fig_corr]:
        fig.update_layout(template="plotly_white", margin=dict(l=40, r=30, t=70, b=80))

    return fig1, fig2, fig3, fig4, fig5, fig_corr
