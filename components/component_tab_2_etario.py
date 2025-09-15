from dash import html, dcc
import polars as pl

# Valores únicos para los dropdowns
opciones_sexo = ["Ambos sexos", "Hombres", "Mujeres"]
opciones_edad = [
    "Total", "Menores de 25 años", "25 y más años",
    "De 16 a 19 años", "De 20 a 24 años",
    "De 25 a 54 años", "De 55 y más años"
]


def component_tab_2_etario():
    return html.Div([
        html.H4("📊 Paro por Sexo, Grupo Etario y Comunidad/Ciudad Autónoma", style={
            "textAlign": "center",
            "marginBottom": "1rem",
            "marginTop": "0.5rem",
            "fontWeight": "bold"
        }),

        # Dropdowns y botón en una sola línea
        html.Div([
            dcc.Dropdown(
                id="dropdown-sexo-etario-tab2",
                options=[{"label": s, "value": s} for s in opciones_sexo],
                value="Ambos sexos",
                clearable=False,
                style={"width": "24vw", "marginRight": "1rem"}
            ),
            dcc.Dropdown(
                id="dropdown-edad-etario-tab2",
                options=[{"label": e, "value": e} for e in opciones_edad],
                value="Total",
                clearable=False,
                style={"width": "24vw", "marginRight": "1rem"}
            ),
            html.Button("Confirmar", id="btn-confirmar-etario-tab2", n_clicks=0, style={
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
        dcc.Graph(id="grafico-etario-tab2", style={"height": "auto", "width": "100%"}, config={"displayModeBar": False})
    ], className="contenido-sub-pestana tab2-hijo", style={
        "width": "100%",
        "height": "auto",
        "padding": "1rem"
    })
