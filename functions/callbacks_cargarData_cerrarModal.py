from dash import Dash, dcc, html, Input, Output, State, callback, ctx
import dash_bootstrap_components as dbc
from dash.exceptions import PreventUpdate
import plotly.graph_objects as go
import requests
from datetime import datetime, date, timedelta
from zoneinfo import ZoneInfo
import polars as pl
from pathlib import Path
from functools import partial
from utils.utils import ubicar_provincia_ine, empleos_por_provincia, cargar_json, capitales_lista, guardar_json


# 🪟 Callback para cerrar el modal cuando la data esté lista
@callback(
    Output("modal-loading", "is_open"),
    Input("store-df-empleos", "data"),
    prevent_initial_call=True
)
def cerrar_modal(data):
    return False if data else True


# 🧠 Callback para cargar la data
@callback(
    Output("store-df-empleos", "data"),
    Output("store-df-municipios", "data"),
    Output("store-df-capitales", "data"),
    Output("store-df-capitales-tab2", "data"),
    Output("store-df-empleo-sector-provincia-tab2", "data"),
    Output("store-df-paro-empleo-actividad-tab2", "data"),
    Output("store-df-paro-comunidad-etario-tab2", "data"),
    Output("store-df-siglas-tab2", "data"),
    Output("store-df-resumen-prov-com", "data"),
    Output("cargo-data-externa", "data"),
    Input("interval-loader", "n_intervals"),
    prevent_initial_call=True
)
def cargar_data(n):
    hoy = datetime.now().date()
    ayer = hoy - timedelta(days=1)
    hora_actual = datetime.now(ZoneInfo("America/Caracas")).hour
    url = "https://raw.githubusercontent.com/aliskairraul/scraping-distribuye/main/data/db/base.parquet"
    carpeta_data = Path("data")
    carpeta_empleos = carpeta_data / "db"
    carpeta_tab2 = carpeta_data / "tab_2"
    ruta_base_datos_empleos = carpeta_empleos / "base.parquet"
    ruta_control_actualizacion_empleos = carpeta_empleos / "control_actualizacion_empleo.json"
    ruta_base_datos_municipios = carpeta_data / "municipios.csv"
    ruta_base_datos_capitales = carpeta_data / "capitales_municipios.csv"
    ruta_empleo_sector_provincia_tab2 = carpeta_tab2 / "Distribucion_Empleo_xSector_xProvincia.csv"
    ruta_paro_empleo_actividad_tab2 = carpeta_tab2 / "Paro_Empleo_Actividad_xProvincia.csv"
    ruta_paro_comunidad_etario_tab2 = carpeta_tab2 / "Paro_xComunidad_GrupoEtario.csv"
    ruta_siglas_tab2 = carpeta_tab2 / "siglas.csv"
    ruta_diccionario_provincias = carpeta_data / "diccionario_provincias.json"
    diccionario_provincias = cargar_json(ruta=ruta_diccionario_provincias)

    # CONSIGUIENDO LA DATA PARA `df_empleos`
    control_actualizacion_empleo = cargar_json(ruta=ruta_control_actualizacion_empleos)
    hora_actualizacion = control_actualizacion_empleo["ultima_hora"]
    fecha_actualizacion_str = control_actualizacion_empleo["ultima_fecha"]
    fecha_actualizacion = datetime.strptime(fecha_actualizacion_str, "%Y-%m-%d").date()
    consiguio_data_empleo_externa = False
    df_empleos = pl.DataFrame({"data": True})
    if ruta_base_datos_empleos.exists():
        if (fecha_actualizacion == hoy and (hora_actualizacion >= 19 or hora_actual < 19)) \
           or (fecha_actualizacion == ayer and (hora_actualizacion >= 19 and hora_actual < 19)):

            df_empleos = pl.read_parquet(ruta_base_datos_empleos)
            consiguio_data_empleo_externa = True
    if not consiguio_data_empleo_externa:
        try:
            response = requests.get(url)
            if response.status_code == 200:
                with open(str(ruta_base_datos_empleos.resolve()), "wb") as f:
                    f.write(response.content)
                df_empleos = pl.read_parquet(ruta_base_datos_empleos)
                control_actualizacion_empleo["ultima_fecha"] = str(hoy)
                control_actualizacion_empleo["ultima_hora"] = hora_actual
                guardar_json(archivo=control_actualizacion_empleo, ruta=ruta_control_actualizacion_empleos)

                consiguio_data_empleo_externa = True
        except Exception:
            pass
    # SI TIENE EL df_empleos hay que castear "Fecha" y aplicar ciertos cambios
    if consiguio_data_empleo_externa:
        df_empleos = df_empleos.with_columns(pl.col('Fecha').cast(pl.Date).alias("Fecha"))
        # OJO FUNCION PARCIAL PARA MAPEAR COLUMNAS
        parcial_ubicar_provincia_ine = partial(ubicar_provincia_ine, diccionario=diccionario_provincias)
        df_empleos = df_empleos.with_columns(
            pl.col("Provincia").map_elements(parcial_ubicar_provincia_ine, return_dtype=pl.String).alias("Provincia_Ine")
        )

    # CONSIGUIENDO LA DATA PARA `df_municipios`
    df_municipios = pl.read_csv(ruta_base_datos_municipios)
    df_municipios = df_municipios.with_columns(pl.col('Altitud').cast(pl.Int64).alias('Altitud'))

    # Data de TODAS LAS CAPITALES para el tab2
    columnas = ['Comunidad', 'Provincia', 'Municipio', 'Habitantes']
    mask = df_municipios['Municipio'].is_in(capitales_lista)
    df_tab2_capitales = df_municipios.filter(mask)
    df_tab2_capitales = df_tab2_capitales.select(columnas)
    df_tab2_capitales = df_tab2_capitales.sort(columnas)

    # CONSIGUIENDO LA DATA PARA `df_capitales`
    df_capitales = pl.read_csv(ruta_base_datos_capitales)
    df_capitales = df_capitales.with_columns(pl.col('Altitud').cast(pl.Int64).alias('Altitud'))
    # OJO FUNCION PARCIAL PARA MAPEAR COLUMNAS
    if consiguio_data_empleo_externa:
        parcial_empleos_por_provincia = partial(empleos_por_provincia, df=df_empleos)
        df_capitales = df_capitales.with_columns(
            pl.col('Provincia').map_elements(parcial_empleos_por_provincia, return_dtype=pl.Int64).alias("Cant_Empleos")
        )

    # DATA PARA TAB2 Distribucion del Empleo x Sector x Provincia
    df_empleo_sector_provincia = pl.read_csv(ruta_empleo_sector_provincia_tab2, separator=";")

    # DATA PARA TAB2 Tasas de Paro, Empleo y Actividad por Provincia
    df_paro_empleo_actividad = pl.read_csv(ruta_paro_empleo_actividad_tab2, separator=";")

    # DATA PARA TAB2 Tasas de Paro por Comunidad y Grupo Etario
    df_paro_comunidad_etario = pl.read_csv(ruta_paro_comunidad_etario_tab2, separator=";")

    # DATA PARA TAB2 Siglas de los Entes y Ministerios mas importantes en España
    df_siglas = pl.read_csv(ruta_siglas_tab2, separator=";")

    # DATA DE LAS 52 PROVINCIAS CON SUS RESPECTIVAS COMUNIDADES
    df_prov_com = (
        df_municipios
        .select(["Provincia", "Comunidad"])
        .group_by("Provincia")
        .agg([pl.col("Comunidad").first()])
        .sort("Provincia")
    )

    # EN CASO DE NO HABER PODIDO ENCONTRAR LA DATA DE LOS EMPLEOS LA SIGUIENTE VARIABLE SE LO HACE SABER A LA CALLBACK CORRESPONDIENTE
    store_carga_externa = {"cargo_correctamente": consiguio_data_empleo_externa}

    return df_empleos.to_dicts(), df_municipios.to_dicts(), df_capitales.to_dicts(), df_tab2_capitales.to_dicts(), df_empleo_sector_provincia.to_dicts(), \
        df_paro_empleo_actividad.to_dicts(), df_paro_comunidad_etario.to_dicts(), df_siglas.to_dicts(), df_prov_com.to_dicts(), store_carga_externa
