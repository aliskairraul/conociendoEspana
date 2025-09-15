from dash import html, dcc

opciones_sexo = ["Ambos sexos", "Hombres", "Mujeres"]
opciones_tasa = ["Tasa de actividad", "Tasa de paro de la población", "Tasa de empleo de la población"]


def component_tab_2_paro_empleo_act_provincia():
    # Componentes visuales
    return html.Div([
        html.H4("📊 Tasas de Paro, Empleo y Actividad por Sexo y Provincia", style={
            "textAlign": "center",
            "marginBottom": "1rem",
            "marginTop": "0.5rem",
            "fontWeight": "bold"
        }),

        # Dropdowns y botón
        html.Div([
            dcc.Dropdown(
                id="dropdown-sexo-paro-empleo-actividad-tab2",
                options=[{"label": s, "value": s} for s in opciones_sexo],
                value="Ambos sexos",
                clearable=False,
                style={"width": "24vw", "marginRight": "1rem"}
            ),
            dcc.Dropdown(
                id="dropdown-tasa-paro-empleo-actividad-tab2",
                options=[{"label": t, "value": t} for t in opciones_tasa],
                value="Tasa de actividad",
                clearable=False,
                style={"width": "24vw", "marginRight": "1rem"}
            ),
            html.Button("Confirmar", id="btn-confirmar-paro-empleo-actividad-tab2", n_clicks=0, style={
                "width": "8vw",
                "backgroundColor": "#5a7a91",
                "color": "white",
                "border": "none",
                "padding": "0.5rem",
                "fontWeight": "bold",
                "marginRight": "10px",
            }, className="btn btn-primary")
        ], style={
            "display": "flex",
            "flexDirection": "row",
            "justifyContent": "center",
            "alignItems": "center",
            "marginBottom": "2rem",
            "maarginLeft": "1rem",
        }),

        # Gráfico de barras
        dcc.Graph(id="grafico-barra-tab2", style={"height": "auto", "width": "100%"}, config={"displayModeBar": False})
    ], className="contenido-sub-pestana tab2-hijo", style={
        "width": "100%",
        "height": "auto",
        "padding": "1rem"
    })
