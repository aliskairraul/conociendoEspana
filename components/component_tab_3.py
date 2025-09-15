from dash import dcc, html
import dash_bootstrap_components as dbc

component_tab_3 = dbc.Container([
    dbc.Row(
        [
            dbc.Col(
                html.Div([
                    dcc.Graph(
                        id="mapa-capitales-tab3",
                        config={"displayModeBar": False},
                        style={
                            "height": "100%",
                            "width": "100%",
                            "overflow": "hidden",
                            "border": "1px solid #ccc",
                            "borderRadius": "8px"
                        }
                    )
                ], style={"height": "100%"}),
                md=8, lg=8   # class_name="contenido-sub-pestana"
            ),
            dbc.Col([
                html.Div(id="tab-3-right", className="tab-3-right", style={"flex": "0 0 57%", "marginBottom": "3%"}),
                html.Div(id="tabla-tab-3", style={"flex": "0 0 40%"})
            ], md=4, lg=4, style={"display": "flex", "flexDirection": "column", "height": "100%"})
            # dbc.Col([
            #     html.Div(id="tab-3-right", className="tab-3-right"),
            #     html.Div(id="tabla-tab-3")
            # ], md=4, lg=4  # class_name="contenido-sub-pestana"
            # )
        ],
        justify="between", className="g-4 ", class_name="contenido-sub-pestana"
    )
], fluid=True, className="contenido-pestana")
