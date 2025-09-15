from dash import html, dash_table
import polars as pl


def generar_tabla_localidades(df_municipios: pl.DataFrame):
    # Filtrar por tipo de localidad relevante o capital
    df_filtrado = df_municipios.filter(
        pl.col("Tipo_Localidad").is_in(["RELEVANTE", "CAPITAL"])
    )

    # Ordenar por Comunidad, Provincia, Municipio
    columnas_ordenar = ["Comunidad", "Provincia", "Municipio"]
    df_filtrado = df_filtrado.sort(columnas_ordenar)

    # Convertir a lista de diccionarios para Dash
    data = df_filtrado.select(["Comunidad", "Provincia", "Municipio", "Habitantes"]).to_dicts()

    # Paleta de colores base (solo claro y oscuro por Comunidad)
    colores_base = [
        {"claro": "#E3F2FD", "oscuro": "#90CAF9"},  # Azul
        {"claro": "#F1F8E9", "oscuro": "#C5E1A5"}   # Verde
    ]

    # Generar estilos condicionales
    estilos = []
    comunidad_actual = None
    color_index = -1

    for i, fila in enumerate(data):
        nueva_comunidad = fila["Comunidad"]
        tipo = df_filtrado[i, "Tipo_Localidad"]

        if nueva_comunidad != comunidad_actual:
            comunidad_actual = nueva_comunidad
            color_index = (color_index + 1) % len(colores_base)

        tono = "oscuro" if tipo == "CAPITAL" else "claro"

        estilos.append({
            "if": {"row_index": i},
            "backgroundColor": colores_base[color_index][tono],
            "color": "black"
        })

    tabla = dash_table.DataTable(
        columns=[
            {"name": "Comunidad", "id": "Comunidad"},
            {"name": "Provincia", "id": "Provincia"},
            {"name": "Municipio", "id": "Municipio"},
            # {"name": "Habitantes", "id": "Habitantes", "type": "numeric", "format": {"specifier": ","}}
            {"name": "Habitantes", "id": "Habitantes", "type": "numeric", "format": {"locale": {"group": ".", "decimal": ","},
                                                                                     "specifier": ",.0f"}}
        ],
        data=data,
        fixed_rows={"headers": True},
        style_table={"height": "60vh", "overflowY": "auto", "width": "100%"},
        style_cell={
            "textAlign": "left",
            "padding": "8px",
            "fontFamily": "Arial",
            "fontSize": "14px",
            "whiteSpace": "normal",
            "minWidth": "120px"
        },
        style_header={
            "backgroundColor": "#f8f9fa",
            "fontWeight": "bold",
            "borderBottom": "2px solid #dee2e6"
        },
        style_data_conditional=estilos,
    )

    return html.Div([
        html.H4("📍 Principales Localidades de España (Tonalidad Oscura = Capital de Provincia)", style={
            "textAlign": "center",
            "marginBottom": "1rem",
            "marginTop": "0.5rem",
            "fontWeight": "bold"
        }),
        tabla
    ], className="contenido-sub-pestana tab2-hijo", style={"width": "100%", "height": "100%", "padding": "1rem"})
