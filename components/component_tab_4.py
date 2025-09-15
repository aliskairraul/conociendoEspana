# components/component_tab_4.py
from dash import dcc, html
import dash_bootstrap_components as dbc

component_tab_4 = dbc.Container([
    dbc.Row(justify="between", className="g-4 contenido-sub-pestana", id="tab-4")
], fluid=True, className="contenido-pestana")


def componente_tab4_vacio() -> html.Div:
    return html.Div([
        html.Div("Sin Datos... No Pudo Conectarse a la Base de Datos", style={
            "textAlign": "center",
            "color": "#666",
            "marginTop": "20px"
        })
    ], className="p-3 bg-light rounded-3 contenido-sub-pestana", style={
        "flexGrow": 1,
        "display": "flex",
        "flexDirection": "column",
        "justifyContent": "center",
        "alignItems": "center",
        # "height": "30vh",
        "overflow": "hidden"
        # "border": "1px solid #ccc"
    })
# component_tab_4 = dbc.Container([
#     dbc.Row(
#         [
#             dbc.Col(
#                 html.Div([
#                     dcc.Graph(
#                         id="mapa-capitales",
#                         config={"displayModeBar": False},
#                         style={
#                             "height": "600px",
#                             "width": "100%",
#                             "overflow": "hidden",
#                             "border": "1px solid #ccc",
#                             "borderRadius": "8px"
#                         }
#                     )
#                 ]),
#                 md=6, lg=7,
#             ),
#             dbc.Col(id="tab-4-right", md=6, lg=5),
#         ],
#         justify="between", className="g-4"
#     )
# ], fluid=True)
