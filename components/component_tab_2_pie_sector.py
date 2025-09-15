from dash import html, dcc
import dash_bootstrap_components as dbc
from utils.utils import opciones_provincia


def component_tab_2_pie_sector():
    return html.Div([
        html.H4("📊 Distribución de los Empleos por Sector Económico / Provincia", style={
            "textAlign": "center",
            "marginBottom": "1rem",
            "marginTop": "0.5rem",
            "fontWeight": "bold"
        }),

        # Dropdowns y botón en una sola línea
        html.Div([
            dcc.Dropdown(
                id="dropdown-provincia-pie",
                options=[{"label": s, "value": s} for s in opciones_provincia],
                value="Total Nacional",
                clearable=False,
                style={"width": "24vw", "marginRight": "1rem"}
            ),
            html.Button("Confirmar", id="btn-seleccionar-provincia-pie", n_clicks=0, style={
                "width": "8vw",
                "backgroundColor": "#5a7a91",
                "color": "white",
                "border": "none",
                "padding": "0.5rem",
                "fontWeight": "bold"
            }, className="btn btn-primary")
        ], style={
            "display": "flex",
            "flexDirection": "row",
            "justifyContent": "center",
            "alignItems": "center",
            "marginBottom": "2rem",
            "marginLeft": "1rem"
        }),

        # Gráfico de barras horizontales
        dcc.Graph(id="grafico-pie-sector", style={"height": "auto", "width": "100%"}, config={"displayModeBar": False})
    ], className="contenido-sub-pestana tab2-hijo", style={
        "width": "100%",
        "height": "auto",
        "padding": "1rem"
    })

# component_tab_2_pie_sector = html.Div([
#     html.H4("📊 Distribución Activos por Sector Económico / Provincia", style={
#         "textAlign": "center",
#         "marginBottom": "1rem",
#         "marginTop": "0.5rem",
#         "fontWeight": "bold"
#     }),

#     dbc.Row([
#         dbc.Col([
#             dcc.Dropdown(
#                 id="dropdown-provincia-pie",
#                 placeholder="Seleccione una provincia...",
#                 clearable=False,
#                 value="Total Nacional",
#                 style={"width": "100%"}
#             )
#         ], width=6),
#         dbc.Col([
#             html.Button("Confirmar", id="btn-seleccionar-provincia-pie", n_clicks=0, className="btn btn-primary", style={"marginRight": "10px", "backgroundColor": "#5a7a91"}),
#             html.Button("Limpiar", id="btn-limpiar-provincia-pie", n_clicks=0, className="btn btn-secondary", style={"backgroundColor": "#DC3545"})
#         ], width="auto", style={"display": "flex", "alignItems": "center"})
#     ], justify="center", style={"marginBottom": "2rem"}),

#     dcc.Graph(id="grafico-pie-sector", style={"height": "auto"}, config={"displayModeBar": False}),

# ], className="contenido-sub-pestana tab2-hijo", style={"width": "100%", "height": "auto", "padding": "1rem"})
