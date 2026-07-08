import json
import unicodedata
from functools import lru_cache

import geopandas as gpd
import pandas as pd
import plotly.express as px

GEOJSON_PATH = "geoBoundaries-PAN-ADM2.geojson"
POPULATION_CSV_PATH = "datos_sociodemográfica_población_población_total_distritos.csv"


def normalize_text(value):
    if pd.isna(value):
        return ""
    text = str(value).strip().upper()
    text = unicodedata.normalize("NFKD", text)
    text = "".join(char for char in text if not unicodedata.combining(char))
    text = " ".join(text.split())
    return text


def read_population_csv():
    try:
        df = pd.read_csv(POPULATION_CSV_PATH, encoding="utf-8-sig")
    except UnicodeDecodeError:
        df = pd.read_csv(POPULATION_CSV_PATH, encoding="latin1")

    df["Valor"] = pd.to_numeric(df["Valor"], errors="coerce")
    df = df.dropna(subset=["Valor"])
    df["distrito_key"] = df["Nombre Distrito"].apply(normalize_text)
    return df


@lru_cache(maxsize=1)
def load_panama_data():
    gdf = gpd.read_file(GEOJSON_PATH)
    if gdf.crs is None:
        gdf = gdf.set_crs(epsg=4326)
    else:
        gdf = gdf.to_crs(epsg=4326)

    population_df = read_population_csv()
    gdf["distrito_key"] = gdf["shapeName"].apply(normalize_text)

    merged = gdf.merge(
        population_df,
        on="distrito_key",
        how="left",
    )

    merged["Población"] = merged["Valor"]
    merged["Distrito"] = merged["shapeName"]
    merged["Provincia"] = merged["Nombre Provincia"].fillna("Sin provincia")

    return merged


def get_map_summary():
    gdf = load_panama_data()
    total_population = int(gdf["Población"].fillna(0).sum())
    districts_count = int(gdf["Distrito"].nunique())

    province_summary = (
        gdf.dropna(subset=["Población"])
        .groupby("Provincia", as_index=False)["Población"]
        .sum()
        .sort_values("Población", ascending=False)
    )

    district_summary = gdf.dropna(subset=["Población"]).sort_values("Población", ascending=False)

    top_province = province_summary.iloc[0]["Provincia"].title() if not province_summary.empty else "No disponible"
    top_district = district_summary.iloc[0]["Distrito"] if not district_summary.empty else "No disponible"

    return {
        "total_population": total_population,
        "districts_count": districts_count,
        "top_province": top_province,
        "top_district": top_district,
    }


def create_panama_map():
    gdf = load_panama_data()
    geojson = json.loads(gdf.to_json())

    center = {
        "lat": float(gdf.geometry.centroid.y.mean()),
        "lon": float(gdf.geometry.centroid.x.mean()),
    }

    fig = px.choropleth_mapbox(
        gdf,
        geojson=geojson,
        locations="shapeID",
        featureidkey="properties.shapeID",
        color="Población",
        hover_name="Distrito",
        hover_data={
            "Provincia": True,
            "Población": ":,.0f",
            "shapeID": False,
        },
        color_continuous_scale="Blues",
        mapbox_style="carto-positron",
        zoom=6.3,
        center=center,
        opacity=0.75,
        title="Mapa interactivo de población total por distrito en Panamá",
    )

    fig.update_layout(
        height=650,
        margin={"r": 0, "t": 60, "l": 0, "b": 0},
        coloraxis_colorbar={"title": "Población"},
    )
    return fig


def create_population_treemap():
    gdf = load_panama_data().dropna(subset=["Población"])
    treemap_df = gdf[["Provincia", "Distrito", "Población"]].copy()
    treemap_df["Provincia"] = treemap_df["Provincia"].str.title()

    fig = px.treemap(
        treemap_df,
        path=["Provincia", "Distrito"],
        values="Población",
        color="Población",
        color_continuous_scale="Blues",
        title="Treemap de población por provincia y distrito",
        hover_data={"Población": ":,.0f"},
    )

    fig.update_layout(
        height=650,
        margin=dict(l=20, r=20, t=60, b=20),
        template="plotly_white",
    )
    return fig
