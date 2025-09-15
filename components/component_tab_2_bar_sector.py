from dash import html, dcc
import dash_bootstrap_components as dbc

opciones_sector = ["Agricultura", "Construcción", "Industria", "Servicios"]
opciones_rango = ["5 Mayores y Menores", "10 Mayores y Menores"]


def component_tab_2_bar_sector():
    return html.Div([
        html.H4("🏗️ Provincias con Mas y Menos Oportunidades (proporcional) según Sector Económico", style={
            "textAlign": "center",
            "marginBottom": "1rem",
            "marginTop": "0.5rem",
            "fontWeight": "bold"
        }),

        # Dropdowns y botón en una sola línea
        html.Div([
            dcc.Dropdown(
                id="dropdown-sector-bar",
                options=[{"label": s, "value": s} for s in opciones_sector],
                value="Industria",
                clearable=False,
                style={"width": "24vw", "marginRight": "1rem"}
            ),
            dcc.Dropdown(
                id="dropdown-rango-bar",
                options=[{"label": e, "value": e} for e in opciones_rango],
                value="5 Mayores y Menores",
                clearable=False,
                style={"width": "24vw", "marginRight": "1rem"}
            ),
            html.Button("Confirmar", id="btn-confirmar-bar", n_clicks=0, style={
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
        dcc.Graph(id="grafico-bar-sector", style={"height": "auto", "width": "100%"}, config={"displayModeBar": False})
    ], className="contenido-sub-pestana tab2-hijo", style={
        "width": "100%",
        "height": "auto",
        "padding": "1rem"
    })
