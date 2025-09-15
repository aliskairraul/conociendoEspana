from dash import html

component_tab4_right_inicio = html.Div([
    html.H3("Mapa Oportunidades Laborales", className="text-center my-3"),
    html.Br(),
    html.Ul([
        html.Li(html.P("El mapa de la izquierda representa la España Peninsular (sin Islas ni Ciudades Autónomas)")),
        html.Li(html.P("Los Puntos rojos representan la ubicación de las CAPITALES de las Provincias")),
        html.Li(html.P("Al posicionar el Mouse sobre los puntos tendrás detalle de Nombres de Comunidades, Provincias, etc")),
        html.Li(html.P("Si haces CLICK en un punto tendrás en una tabla los empleos encontrados en la Provincia completa en los últimos 15 días")),
        html.Li([
            html.P("Las páginas consultadas para la obtención de la data en esta pestaña son:"),
            html.Ul([
                html.Li(html.P("https://www.randstad.es/")),
                html.Li(html.P("https://www.tecnoempleo.com/")),
                html.Li(html.P("https://www.trabajos.com/")),
            ], className="ms-3")  # Puedes ajustar el margen para la sublista
        ])
    ], className="ms-4")
], className="p-3 bg-light rounded-3 tab-4-right")


def component_tab4_right_no_empleos(provincia: str) -> html.Div:
    return html.Div([
        html.P(f"En los ultimos 15 dias no encontramos empleos en la provincia {provincia} "),
    ], className="ms-4 tab-4-right")
