from dash import html, dcc
import dash_bootstrap_components as dbc

component_tab_2 = dbc.Container([
    dbc.Col([
        # Contenedor del componente actual del carrusel
        dbc.Row(
            id="contenido-tab2",
            className="contenido-carrusel",
            style={
                "display": "flex",
                "flexDirection": "row",
                "height": "68vh",
                "width": "100%",
                "justifyContent": "center",
                "alignItems": "center",
                "marginTop": "0rem"
            }
        ),

        # Contenedor de los botones de navegación
        dbc.Row(
            dbc.Col([
                html.Button("⏮️ Anterior", id="btn-anterior-tab2", n_clicks=0, className="btn-navegacion", style={"marginRight": "10px"}),
                html.Button("⏭️ Siguiente", id="btn-siguiente-tab2", n_clicks=0, className="btn-navegacion")
            ], width="auto", style={"display": "flex", "justifyContent": "center", "marginBottom": "0rem"}
            ),
            className="contenedor-botones",
            style={"height": "3vh", "width": "100%", "justifyContent": "center"}
        ),
    ], id="col-tab2", style={"marginBottom": "2rem", "marginTop": "0rem", "overflowY": "hidden", "height": "76vh"}),
    dcc.Store(id="store-indice-tab2", data=0)
], fluid=True, className='contenido-pestana', id='tab2_component', style={"marginBottom": "0rem", "marginTop": "0rem", "overflowY": "hidden"})
#  , "overflowY": "hidden"
