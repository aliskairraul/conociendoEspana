from dash import Dash, dcc, html, Input, Output, State, callback, ctx
import dash_bootstrap_components as dbc
from dash.exceptions import PreventUpdate
import plotly.graph_objects as go
import polars as pl
from components.component_tab_4 import componente_tab4_vacio
from components.component_tab_4_right import component_tab4_right_inicio, component_tab4_right_no_empleos
from components.component_tab_4_mapa import renderizar_mapa_tab4
from components.component_tab_4_tabla import component_tab4_tabla
from utils.utils import extrae_empleos_provincia


# CALLBACK PARA SABER LO SELECCIONADO EN EL MAPA PESTAÑA 4
@callback(
    Output("store-click-map-tab4", "data"),
    Input("mapa-capitales-tab4", "clickData"),
    prevent_initial_call=True
)
def guardar_click_mapa_tab4(click_data):
    return click_data


#  CALLBACK PARA VOLVER AL MAPA DE LA PESTAÑA 4 DESDE LA TABLA
@callback(
    Output("store-click-back-tab4", "data"),
    Input("btn-volver-mapa-tab4", "n_clicks"),
    prevent_initial_call=True
)
def guardar_click_back_tab4(nclicks):
    return True


#  CALLBACK QUE ACTUALIZA LA PESTAÑA TAB-4
@callback(
    Output("tab-4", "children"),
    Input("store-df-capitales", "data"),
    Input("store-df-empleos", "data"),
    Input("tabs", "active_tab"),
    Input("store-click-map-tab4", "data"),
    Input("store-click-back-tab4", "data"),
    Input("cargo-data-externa", "data"),
)
def actualizar_tab_4(data_capitales, data_empleos, tab, click_data, click_volver, store_carga_externa):
    if tab != "tab-4":
        raise PreventUpdate

    cargo_data_externa_correctamente = store_carga_externa["cargo_correctamente"]
    if not cargo_data_externa_correctamente:
        return componente_tab4_vacio()

    trigger_id = ctx.triggered_id
    if trigger_id == "store-click-back-tab4":
        click_data = None

    provincia_seleccionada = ""
    provincias_con_empleos = []
    df_capitales = pl.DataFrame(data_capitales)
    figura = renderizar_mapa_tab4(df_capitales=df_capitales)
    hubo_click_en_provincia = False

    if click_data and "text" in click_data["points"][0]:
        hubo_click_en_provincia = True
        texto = click_data["points"][0]["text"]
        provincia_seleccionada = texto.split(":")[2].replace("</b>", "").replace("<br><b>Capital", "").strip()
        df_empleos = pl.DataFrame(data_empleos)
        provincias_con_empleos = df_empleos["Provincia_Ine"].unique().to_list()

    if provincia_seleccionada in provincias_con_empleos:
        df_filtrado = extrae_empleos_provincia(provincia_ine=provincia_seleccionada, df=df_empleos)
        return [
            dbc.Col(
                component_tab4_tabla(df=df_filtrado, provincia=provincia_seleccionada),
                width=12, class_name="contenido-sub-pestana"
            )
        ]

    component_tab4_right = component_tab4_right_no_empleos(provincia=provincia_seleccionada) if hubo_click_en_provincia else component_tab4_right_inicio

    # Vista inicial con mapa y panel derecho
    return [
        dbc.Col(
            dcc.Graph(
                id="mapa-capitales-tab4",
                figure=figura,
                config={"displayModeBar": False},
                style={
                    "height": "100%",
                    "width": "100%",
                    "overflow": "hidden",
                    "border": "1px solid #ccc",
                    "borderRadius": "8px"
                }
            ),
            md=6, lg=7, class_name="contenido-sub-pestana"
        ),
        dbc.Col(
            component_tab4_right,
            md=6, lg=5,
            id="tab-4-right",
            class_name="contenido-sub-pestana"
        )
    ]
