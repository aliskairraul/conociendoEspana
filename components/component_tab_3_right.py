from dash import html, dcc
import dash_bootstrap_components as dbc


def component_tab3_right(mensaje_h6: str,
                         boton_activo_radios: bool,
                         boton_activo_drop: bool,
                         boton_activo_limpiar: bool,
                         radioitems_values: dict,
                         drop_value: str,
                         localidades_list: list):
    return dbc.Container([
        html.Div([
            # html.Br(),
            html.H6(f"{mensaje_h6}")
        ], style={"textAlign": "center", "marginTop": "0.75rem"}),

        html.Div(style={
            "height": "1px",
            "backgroundColor": "#999",
            "margin": "10px 0"
        }),
        #  ********************************  BLOQUE DROP + BOTON
        html.Div([
            html.Div([
                html.H6("Dist. Localidad Específica"),
                dcc.Dropdown(
                    id="dropdown-localidad-tab3",
                    options=[{"label": loc, "value": loc} for loc in localidades_list],
                    value=drop_value,
                    placeholder="Selecciona una localidad",
                    clearable=True,
                    style={"width": "100%", "fontSize": "12px"}
                )
            ], style={"width": "56%", "display": "inline-block", "verticalAlign": "top", "marginLeft": "2%"}),

            html.Div([
                html.Button(
                    "Calcular",
                    id="btn-drop-tab3",
                    n_clicks=0,
                    disabled=not boton_activo_drop,
                    style={
                        "borderRadius": "8px",
                        "padding": "8px 16px",
                        "backgroundColor": "#5a7a91" if boton_activo_drop else "#CCCCCC",   # #5a7a91  #28A745
                        "color": "white",
                        "border": "none",
                        "cursor": "pointer" if boton_activo_drop else "not-allowed",
                        "marginTop": "24px",  # Alineación vertical con el dropdown
                        "width": "80%"
                    }
                )
            ], style={"width": "38%", "display": "inline-block", "verticalAlign": "top", "marginLeft": "4%"})
        ], style={"marginTop": "10px", "marginBottom": "10px"}),
        #  ********************************  FIN BLOQUE DROP + BOTON
        html.Div(style={
            "height": "1px",
            "backgroundColor": "#999",
            "margin": "10px 0"
        }),
        #  ********************************  BLOQUE RADIOITEMS
        html.Div([
            html.H6("Ubicar Localidades Cercanas")
        ], style={"textAlign": "center"}),
        html.Div([
            html.Div([
                html.H6("Habitantes"),
                dcc.RadioItems(
                    id="radio-hab",
                    options=[
                        {"label": "1 - 1.000", "value": "1_1000"},
                        {"label": "1.000 - 10.000", "value": "1000_10000"},
                        {"label": "10.000 - 50.000", "value": "10000_50000"},
                        {"label": "50.000 - 300.000", "value": "50000_300000"},
                        {"label": "Más de 300.000", "value": "300000_10000000"},
                    ],
                    value=radioitems_values["hab"],  # "10000_50000",
                    labelStyle={"display": "block"},
                    inputStyle={"marginRight": "5%"}
                )
            ], style={"width": "48%", "display": "inline-block", "verticalAlign": "top", "marginLeft": "4%"}),

            html.Div([
                html.H6("Distancia"),
                dcc.RadioItems(
                    id="radio-km",
                    options=[
                        {"label": "0 - 10 km", "value": "1_10"},
                        {"label": "10km - 20km", "value": "10_20"},
                        {"label": "20km - 50km", "value": "20_50"},
                        {"label": "50km - 100km", "value": "50_100"},
                    ],
                    value=radioitems_values["km"],   # "20_50",
                    labelStyle={"display": "block"},
                    inputStyle={"marginRight": "5%"}
                )
            ], style={"width": "48%", "display": "inline-block", "verticalAlign": "top", "marginLeft": "0%"}
            )
        ], style={"marginTop": "20px"}),
        #  ********************************  BLOQUE RADIOITEMS
        #  ********************************  BOTON DE RADIOITEMS
        html.Div([
            html.Div([
                html.Button(
                    "Confirmar",
                    id="btn-radios-tab3",
                    n_clicks=0,
                    disabled=not boton_activo_radios,
                    style={
                        "borderRadius": "8px",
                        "padding": "8px 16px",
                        "backgroundColor": "#5a7a91" if boton_activo_radios else "#CCCCCC",
                        "color": "white",
                        "border": "none",
                        "cursor": "pointer" if boton_activo_radios else "not-allowed",
                        "width": "120px"
                    }
                )
            ], style={"display": "inline-block", "marginRight": "10px"}),

            html.Div([
                html.Button(
                    "Limpiar",
                    id="btn-limpiar-tab3",
                    n_clicks=0,
                    disabled=not boton_activo_limpiar,
                    style={
                        "borderRadius": "8px",
                        "padding": "8px 16px",
                        "backgroundColor": "#DC3545" if boton_activo_limpiar else "#CCCCCC",  # Rojo estilo "danger"
                        "color": "white",
                        "border": "none",
                        "cursor": "pointer" if boton_activo_limpiar else "not-allowed",
                        "width": "120px"
                    }
                )
            ], style={"display": "inline-block", "marginBottom": "0.25rem"})
        ], style={"marginTop": "20px",
                  "textAlign": "center",
                  "overflow": "hidden"}),
        #  ********************************  FIN BOTON DE RADIOITEMS
        # html.Div(style={
        #     "height": "1px",
        #     "backgroundColor": "#999",
        #     "margin": "10px 0"
        # }),
    ], style={"height": "44vh", "maxHeight": "44vh"})
