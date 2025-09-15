from dash import html, dash_table
import polars as pl
from utils.utils import data_tabla_comunidades


def generar_tabla_comunidades():
    # Crear DataFrame de Polars
    df = pl.DataFrame(data_tabla_comunidades)
    data = df.to_dicts()

    # 🎨 Estilo condicional para filas (azul claro como en localidades)
    estilos = [
        {
            "if": {"row_index": i},
            "backgroundColor": "#E3F2FD",
            "color": "black"
        } for i in range(len(data))
    ]

    tabla_comunidades = dash_table.DataTable(
        columns=[
            {"name": "Comunidad", "id": "Comunidad"},
            {"name": "Tipo", "id": "Tipo"}
        ],
        data=data,
        fixed_rows={"headers": True},
        style_table={
            "height": "60vh",
            "overflowY": "auto",
            "width": "100%"
        },
        style_cell={
            "padding": "8px",
            "fontFamily": "Arial",
            "fontSize": "14px",
            "whiteSpace": "normal",
            "minWidth": "120px"
        },
        style_cell_conditional=[
            {
                "if": {"column_id": "Comunidad"},
                "width": "15vw%",
                "textAlign": "left"
            },
            {
                "if": {"column_id": "Tipo"},
                "width": "15vw",
                "textAlign": "center",
                "fontWeight": "bold"
            }
        ],
        style_header={
            "backgroundColor": "#f8f9fa",
            "fontWeight": "bold",
            "borderBottom": "2px solid #dee2e6"
        },
        style_data_conditional=estilos,
        style_as_list_view=True,
        page_action="none"
    )

    return html.Div([
        html.H4("🏛️ Comunidades y Ciudades Autónomas", style={
            "textAlign": "center",
            "marginBottom": "1rem",
            "marginTop": "0.5rem",
            "fontWeight": "bold"
        }),
        html.Div(tabla_comunidades, style={
            "display": "flex",
            "justifyContent": "center",
            "width": "100%"
        })
    ], className="contenido-sub-pestana tab2-hijo", style={
        "width": "100%",
        "height": "auto",
        "padding": "1rem"
    })
