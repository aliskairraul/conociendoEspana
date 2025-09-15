from dash import Dash, dcc, html, Input, Output, State, callback, ctx
import dash_bootstrap_components as dbc
from dash.exceptions import PreventUpdate
import plotly.graph_objects as go
from functools import partial
import polars as pl
from components.component_tab_3 import component_tab_3
from components.component_tab_3_right import component_tab3_right
from components.component_tab_3_mapa import renderizar_mapa_tab3
from components.component_tab_3_tabla import component_tab3_tabla, componente_tabla_vacia
from utils.utils import distancia_haversine_con_parcial, devolver_lat_lon_seleccionada


# CALLBACK PARA SABER LO SELECCIONADO EN EL MAPA PESTAÑA 3
@callback(
    Output("store-click-map-tab3", "data"),
    Input("mapa-capitales-tab3", "clickData"),
    prevent_initial_call=True
)
def guardar_click_mapa_tab3(click_data):
    return click_data


# GUARDA LOS CLICK DEL BOTON UBICAR DEL DROPDOWN TAB 3
@callback(
    Output("store-btn-drop-tab3", "data"),
    Input("btn-drop-tab3", "n_clicks"),
    prevent_initial_call=True
)
def guardar_click_btn_dropdown(n_clicks):
    return n_clicks


# GUARDA LOS CLICK DEL BOTON UBICAR DEL DROPDOWN TAB 3
@callback(
    Output("store-btn-limpiar-tab3", "data"),
    Input("btn-limpiar-tab3", "n_clicks"),
    prevent_initial_call=True
)
def guardar_click_btn_limpiar_tab3(n_clicks):
    return n_clicks


# GUARDA EL VALUE DEL DROPDOWN
@callback(
    Output("store-dropdown-localidad-tab3", "data"),
    # Input("btn-ubicar-tab3", "n_clicks"),
    Input("dropdown-localidad-tab3", "value"),
    prevent_initial_call=True
)
def guardar_dropdown_tab3(value_drop):
    return {"Localidad": value_drop}


# GUARDA LOS CLICK DEL BOTON DE LOS RADIOITEMS 3
@callback(
    Output("store-btn-radios-tab3", "data"),
    Input("btn-radios-tab3", "n_clicks"),
    prevent_initial_call=True
)
def guardar_click_btn_radios(n_clicks):
    return n_clicks


# GUARDA LOS VALUES DE LOS RADIOITEMS
@callback(
    Output("store-radioitems-tab3", "data"),
    # Input("btn-radios-tab3", "n_clicks"),
    Input("radio-hab", "value"),
    Input("radio-km", "value"),
    prevent_initial_call=True
)
def guardar_radioitems_tab3(radio_hab, radio_km):
    data = {"hab": radio_hab, "km": radio_km}
    return data


@callback(
    Output("mapa-capitales-tab3", "figure"),
    Output("tab-3-right", "children"),
    Output("tabla-tab-3", "children"),
    Input("store-df-capitales", "data"),
    Input("store-df-municipios", "data"),
    Input("tabs", "active_tab"),
    Input("store-click-map-tab3", "data"),
    Input("store-btn-radios-tab3", "data"),
    Input("store-btn-drop-tab3", "data"),
    Input("store-btn-limpiar-tab3", "data"),
    Input("store-radioitems-tab3", "data"),
    Input("store-dropdown-localidad-tab3", "data")
)
def actualizar_tab_3(data_capitales,
                     data_municipios,
                     active_tab,
                     click_mapa_tab3,
                     clicks_btn_radios,
                     clicks_btn_drop,
                     clicks_btn_limpiar,
                     radioitems_values,
                     drop_value):
    if active_tab != "tab-3" or not data_capitales:
        raise PreventUpdate

    trigger_id = ctx.triggered_id

    if trigger_id == "store-btn-limpiar-tab3":
        radioitems_values = {"km": "20_50", "hab": "10000_50000"}
        click_mapa_tab3 = None

    def devolver_dfmapa_dftabla(df: pl.DataFrame):
        # MAPA
        columnas_mapa = ['Municipio', 'Latitud', 'Longitud', 'Comunidad', 'Provincia', 'Altitud', 'Habitantes']
        df_mapa = df.select(columnas_mapa)
        # TABLA
        columnas_tabla = ['Distancia', 'Municipio', 'Habitantes']
        df_tabla = df.select(columnas_tabla)
        df_tabla = df_tabla.with_columns(pl.col('Distancia').cast(pl.Int64))
        df_tabla = df_tabla.sort("Distancia")
        df_tabla.columns = ["Kms", "Localidad", "Hab"]
        return df_mapa, df_tabla

    mostrar_selecc_punto_rojo = False
    mostrar_selecc_estrella = False
    mostrar_localidades_hab_kms = False
    tabla = componente_tabla_vacia()
    km_sup = 0.0
    lat_seleccionada = 0.0
    lon_seleccionada = 0.0
    # lat_buscada = 0.0
    # lon_buscada = 0.0
    capital_seleccionada = ""
    df_capitales = pl.DataFrame(data_capitales)
    df_municipios = pl.DataFrame(data_municipios)
    df_tabla = pl.DataFrame()
    df_mapa = pl.DataFrame()

    # Este if es sencillamente si clickeo alguna capital de provincia en el Mapa
    if click_mapa_tab3 and "text" in click_mapa_tab3["points"][0]:
        texto = click_mapa_tab3["points"][0]["text"]
        capital_seleccionada = texto.split(":")[3].replace("</b>", "").replace("<b>", "").replace("Altitud", "").replace("<br>", "").strip()

        lat_seleccionada, lon_seleccionada = devolver_lat_lon_seleccionada(df=df_capitales, municipio=capital_seleccionada)

        parcial_distancia_haversine = partial(distancia_haversine_con_parcial, capital_seleccionada=capital_seleccionada, df_capitales=df_capitales)
        df_municipios = df_municipios.with_columns(
            pl.struct(["Latitud", "Longitud"]).map_elements(parcial_distancia_haversine, return_dtype=pl.Float64).alias("Distancia")
        )

        if trigger_id == "store-btn-radios-tab3":
            # Ejemplo de value de Habitantes "value": "1000_10000"  Ejemplo de value Kilometros "value": "1_10"  data = {"hab": radio_hab, "km": radio_km}
            hab_inf = int(radioitems_values["hab"].split("_")[0].strip())
            mostrar_localidades_hab_kms = True
            hab_sup = int(radioitems_values["hab"].split("_")[1].strip())
            km_inf = int(radioitems_values["km"].split("_")[0].strip())
            km_sup = int(radioitems_values["km"].split("_")[1].strip())
            mask = (df_municipios['Habitantes'].is_between(hab_inf, hab_sup)) & (df_municipios['Distancia'].is_between(km_inf, km_sup))
            df_data_seleccionada = df_municipios.filter(mask)
            mask = df_data_seleccionada['Municipio'] != capital_seleccionada
            df_data_seleccionada = df_data_seleccionada.filter(mask)
            df_mapa, df_tabla = devolver_dfmapa_dftabla(df=df_data_seleccionada)
            tabla = component_tab3_tabla(df=df_tabla)
            mostrar_selecc_punto_rojo = True

        if trigger_id == "store-btn-drop-tab3":
            localidad_buscar = drop_value["Localidad"]
            # lat_buscada, lon_buscada = devolver_lat_lon_seleccionada(df=df_municipios, municipio=localidad_buscar)
            mask = df_municipios["Municipio"] == localidad_buscar
            df_data_seleccionada = df_municipios.filter(mask)
            df_mapa, df_tabla = devolver_dfmapa_dftabla(df=df_data_seleccionada)
            tabla = component_tab3_tabla(df=df_tabla)
            mostrar_selecc_estrella = True

    mensaje_h6 = "⬅️ Haz click en una Localidad del Mapa" if not capital_seleccionada else f"Localidad Seleccionada ➡️ {capital_seleccionada} 🔴"
    boton_activo_limpiar = False if not capital_seleccionada else True
    boton_activo_radios = False if (mensaje_h6 == "⬅️ Haz click en una Localidad del Mapa" or mostrar_selecc_punto_rojo) else True
    boton_activo_drop = False if (mensaje_h6 == "⬅️ Haz click en una Localidad del Mapa" or not drop_value["Localidad"] or mostrar_selecc_punto_rojo) else True

    drop_value_enviar = None if trigger_id == "store-btn-limpiar-tab3" else drop_value["Localidad"]

    fig = renderizar_mapa_tab3(df_capitales=df_capitales,
                               df_mapa=df_mapa,
                               capital_seleccionada=capital_seleccionada,
                               mostrar_localidades_hab_kms=mostrar_localidades_hab_kms,
                               km_circulo=km_sup,
                               lat_seleccionada=lat_seleccionada,
                               lon_seleccionada=lon_seleccionada,
                               mostrar_selecc_estrella=mostrar_selecc_estrella)

    component = component_tab3_right(mensaje_h6=mensaje_h6,
                                     boton_activo_radios=boton_activo_radios,
                                     boton_activo_drop=boton_activo_drop,
                                     boton_activo_limpiar=boton_activo_limpiar,
                                     radioitems_values=radioitems_values,
                                     #  drop_value=drop_value["Localidad"],
                                     drop_value=drop_value_enviar,
                                     localidades_list=df_municipios["Municipio"].to_list())

    return fig, component, tabla
