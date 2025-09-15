from dash import html, dash_table
import polars as pl


def generar_tabla_provincias(df_provincias: pl.DataFrame):
    # Ordenar por Comunidad y Provincia
    df_provincias = df_provincias.sort(["Comunidad", "Provincia"])
    data = df_provincias.to_dicts()

    # 🎨 Alternar colores por Comunidad
    estilos = []
    comunidad_actual = None
    color_index = -1
    colores_base = [
        "#E3F2FD",  # Azul claro
        "#F1F8E9"   # Verde claro
    ]

    for i, fila in enumerate(data):
        nueva_comunidad = fila["Comunidad"]
        if nueva_comunidad != comunidad_actual:
            comunidad_actual = nueva_comunidad
            color_index = (color_index + 1) % len(colores_base)

        estilos.append({
            "if": {"row_index": i},
            "backgroundColor": colores_base[color_index],
            "color": "black"
        })

    tabla_provincias = dash_table.DataTable(
        columns=[
            {"name": "Comunidad", "id": "Comunidad"},
            {"name": "Provincia", "id": "Provincia"}
        ],
        data=data,
        fixed_rows={"headers": True},
        style_table={
            "height": "auto",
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
                "width": "15vw",
                "textAlign": "left"
            },
            {
                "if": {"column_id": "Provincia"},
                "width": "15vw",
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
        html.H4("🗺️ Comunidades con sus Provincias", style={
            "textAlign": "center",
            "marginBottom": "1rem",
            "marginTop": "0.5rem",
            "fontWeight": "bold"
        }),
        html.Div(tabla_provincias, style={
            "display": "flex",
            "justifyContent": "center",
            "width": "100%"
        })
    ], className="contenido-sub-pestana tab2-hijo", style={
        "width": "100%",
        "height": "auto",
        "padding": "1rem"
    })
