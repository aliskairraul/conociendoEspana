from dash import html, dash_table
import polars as pl


def generar_tabla_siglas(data_siglas):
    df_siglas = pl.DataFrame(data_siglas)
    data = df_siglas.to_dicts()

    # 🎨 Estilo condicional para filas (azul claro como en localidades)
    estilos = [
        {
            "if": {"row_index": i},
            "backgroundColor": "#E3F2FD",
            "color": "black"
        } for i in range(len(data))
    ]

    tabla_siglas = dash_table.DataTable(
        columns=[
            {"name": "Siglas", "id": "Siglas"},
            {"name": "Organismo", "id": "Organismo"}
        ],
        data=data,
        fixed_rows={"headers": True},
        style_table={
            "height": "60vh",  # Igual que localidades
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
                "if": {"column_id": "Siglas"},
                "width": "15vw",
                "textAlign": "center",
                "fontWeight": "bold"
            },
            {
                "if": {"column_id": "Organismo"},
                "width": "35vw",
                "textAlign": "left"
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
        html.H4("📘 Siglas de Organismos y Ministerios", style={
            "textAlign": "center",
            "marginBottom": "1rem",
            "marginTop": "0.5rem",
            "fontWeight": "bold"
        }),
        html.Div(tabla_siglas, style={
            "display": "flex",
            "justifyContent": "center",
            "width": "100%"
        })
    ], className="contenido-sub-pestana tab2-hijo", style={
        "width": "100%",
        "height": "auto",
        "padding": "1rem"
    })
