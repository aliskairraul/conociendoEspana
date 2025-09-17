from dash import Dash, dcc, html, Input, Output, callback
import dash_bootstrap_components as dbc
from components.component_home import component_home
from components.component_tab_2 import component_tab_2
from components.component_tab_3 import component_tab_3
from components.component_tab_4 import component_tab_4
from functions.callbacks_cargarData_cerrarModal import cargar_data, cerrar_modal
from functions.callbacks_component_tab_2 import update_carrusel
from functions.callbacks_component_tab_3 import guardar_click_mapa_tab3, actualizar_tab_3
from functions.callbacks_component_tab_4 import guardar_click_mapa_tab4, guardar_click_back_tab4, actualizar_tab_4


# 🪟 Modal de carga
modal_loading = dbc.Modal(
    [
        dbc.ModalHeader(dbc.ModalTitle("Cargando Data")),
        dbc.ModalBody("Por favor espere mientras se carga la información..."),
    ],
    id="modal-loading",
    is_open=True,
    backdrop="static",
    keyboard=False,
    centered=True
)

# ⏱️ Intervalo para disparar la carga
interval_loader = dcc.Interval(id="interval-loader", interval=500, n_intervals=0, max_intervals=1)

# 📦 Store para guardar el DataFrame
store_cargo_data_correctamente = dcc.Store(id="cargo-data-externa", data={"cargo_correctamente": False})
store_df_empleos = dcc.Store(id="store-df-empleos")
store_df_municipios = dcc.Store(id="store-df-municipios")
store_df_capitales_tab2 = dcc.Store(id="store-df-capitales-tab2")
store_df_empleo_sector_provincia_tab2 = dcc.Store(id="store-df-empleo-sector-provincia-tab2")
store_df_paro_empleo_actividad_tab2 = dcc.Store(id="store-df-paro-empleo-actividad-tab2")
store_df_paro_comunidad_etario_tab2 = dcc.Store(id="store-df-paro-comunidad-etario-tab2")
store_df_siglas_tab2 = dcc.Store(id="store-df-siglas-tab2")
store_df_capitales = dcc.Store(id="store-df-capitales")
store_click_map_tab3 = dcc.Store(id="store-click-map-tab3")
store_click_map_tab4 = dcc.Store(id="store-click-map-tab4")
store_click_back_tab4 = dcc.Store(id="store-click-back-tab4")
store_click_btn_radios_tab3 = dcc.Store(id="store-btn-radios-tab3")
store_radioitems_tab3 = dcc.Store(id="store-radioitems-tab3", data={"km": "20_50", "hab": "10000_50000"})
store_btn_drop_tab3 = dcc.Store(id="store-btn-drop-tab3")
store_dropdown_localidad_tab3 = dcc.Store(id="store-dropdown-localidad-tab3", data={"Localidad": None})
store_btn_limpiar_tab3 = dcc.Store(id="store-btn-limpiar-tab3")
store_df_resumen_prov_com = dcc.Store(id="store-df-resumen-prov-com")

# 🚀 App Dash
app = Dash(
    __name__,
    external_stylesheets=[dbc.themes.BOOTSTRAP],
    suppress_callback_exceptions=True,
    title="España"
)
server = app.server

# 🧱 Layout principal
app.layout = html.Div([
    modal_loading,
    interval_loader,
    store_cargo_data_correctamente,
    store_df_empleos,
    store_df_municipios,
    store_df_capitales_tab2,
    store_df_empleo_sector_provincia_tab2,
    store_df_paro_empleo_actividad_tab2,
    store_df_paro_comunidad_etario_tab2,
    store_df_siglas_tab2,
    store_df_capitales,
    store_click_map_tab3,
    store_click_map_tab4,
    store_click_back_tab4,
    store_click_btn_radios_tab3,
    store_radioitems_tab3,
    store_btn_drop_tab3,
    store_dropdown_localidad_tab3,
    store_btn_limpiar_tab3,
    store_df_resumen_prov_com,

    html.Header([
        dbc.Container([
            html.H2("Un poco de España", className="header-title"),
            dbc.Tabs(
                [
                    dbc.Tab(label="Home", tab_id="tab-1"),
                    dbc.Tab(label="Inf General", tab_id="tab-2"),
                    dbc.Tab(label="Mapa Cercanías", tab_id="tab-3"),
                    dbc.Tab(label="Mapa Empleos", tab_id="tab-4"),
                ],
                id="tabs",
                active_tab="tab-1",
                className="justify-content-end mb-3",
            )
        ], className="header-container")
    ]),

    dbc.Container(
        html.Div(id="tab-content"),
        className="main-content"
    ),

    html.Footer([
        dbc.Container([
            html.Small([
                "© 2025 | Elaborado por ",
                html.A("aliskairraul@gmail.com", href="mailto:aliskairraul@gmail.com", style={
                    "color": "#FFD700",
                    "textDecoration": "none",
                    "fontWeight": "bold",
                    "marginRight": "10px"
                }),
                " - ",
                html.A("Sitio Web", href="https://aliskairraul.github.io", target="_blank", style={
                    "color": "#FFD700",
                    "textDecoration": "none",
                    "fontWeight": "bold",
                    "marginRight": "10px"
                }),
                html.A("LinkedIn", href="https://www.linkedin.com/in/aliskair-rodriguez-782b3641/", target="_blank", style={
                    "color": "#FFD700",
                    "textDecoration": "none",
                    "fontWeight": "bold"
                })
            ], className="footer-text")
        ], className="footer-container")
    ])

])


# 🧭 Callback para renderizar los tabs
@callback(Output("tab-content", "children"), Input("tabs", "active_tab"))
def render_content(tab):
    if tab == "tab-1":
        return component_home
    elif tab == "tab-2":
        return component_tab_2
    elif tab == "tab-3":
        return component_tab_3
    elif tab == "tab-4":
        return component_tab_4


# 🏁 Ejecutar la app
if __name__ == "__main__":
    # app.run_server(debug=False, host="0.0.0.0", port=7860)
    app.run(debug=False)
