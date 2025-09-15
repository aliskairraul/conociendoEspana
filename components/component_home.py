from dash import html
import dash_bootstrap_components as dbc

component_home = dbc.Container([
    dbc.Row([
        # 🖼️ Columna izquierda: Imagen (visible solo en md+)
        dbc.Col(
            html.Img(
                src="/assets/images/espana_3.jpg",
                alt="España",
                className="img-home contenido-sub-pestana"
            ),
            md=9, sm=0, xs=0,
            className="image-col"
        ),

        # 📝 Columna derecha: Texto (visible siempre)
        dbc.Col(
            html.Div([
                html.H4("Un poco de España", id='title_home'),
                html.Br(), html.Br(), html.Br(),
                html.Ul([
                    html.Li([
                        "Información General según INE:",
                        html.Ul([
                            html.Li("Nombrando Comunidades, Provincias, Municipios relevantes"),
                            html.Li("Estadísticas de Empleos en Sectores Primarios de la Economía"),
                            html.Li("Información extraída de  https://www.ine.es/")
                        ], className='textos_pestanas')
                    ], id="contexto", className="pestanas"),
                    html.Br(), html.Br(),
                    html.Li([
                        "Mapa Cercanías de Localidades:",
                        html.Ul([
                            html.Li("Explorando Localidades cercanas a las Capitales Provinciales")
                        ], className='textos_pestanas')
                    ], id="tablero", className="pestanas"),
                    html.Br(), html.Br(),
                    html.Li([
                        "Mapa de Oportunidades Laborales:",
                        html.Ul([
                            html.Li("Oportunidades Laborales en las distintas Provincias de la España Peninsular")
                        ], className='textos_pestanas')
                    ], id="mapa", className="pestanas")
                ])
            ], className="home-content"),
            md=3, sm=12, xs=12, class_name="tab-1-right"
        )
    ], className="no-gutters align-items-stretch contenido-sub-pestana")
], className="work_container contenido-pestana", id="home_component")
