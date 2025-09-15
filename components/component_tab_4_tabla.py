import polars as pl
from dash import html, dash_table


def component_tab4_tabla(df: pl.DataFrame, provincia: str) -> html.Div:
    df = df.sort("Fecha", descending=True).with_columns(
        pl.col("Fecha").dt.strftime("%d-%m-%Y").alias("Fecha")
    )

    return html.Div([
        html.Div([
            html.H6(f"Empleos en la Provincia {provincia[3:]}", className="mb-0"),
            html.Button("← Volver al Mapa", id="btn-volver-mapa-tab4", className="btn btn-secondary btn-back")
        ], className="d-flex justify-content-between align-items-center mb-3"),

        dash_table.DataTable(
            columns=[{"name": col, "id": col} for col in df.columns],
            data=df.to_dicts(),
            fixed_rows={"headers": True},
            style_table={
                "height": "auto",
                "overflowY": "auto",
                "overflowX": "hidden",
                "border": "1px solid #ccc",
                "tableLayout": "fixed"
            },
            style_cell={
                "textAlign": "left",
                "padding": "0.5rem",
                "whiteSpace": "normal",
                "height": "auto"
            },
            style_cell_conditional=[
                {
                    "if": {"column_id": "Fecha"},
                    "width": "6vw",  # ~8% del viewport
                    "textAlign": "center"
                },
                {
                    "if": {"column_id": "Oferta_Empleo"},
                    "width": "15vw",  # Mucho más angosta
                    "whiteSpace": "normal"
                },
                {
                    "if": {"column_id": "Plataforma"},
                    "width": "6vw",  # Mucho más ancha
                    "whiteSpace": "normal"
                },
                {
                    "if": {"column_id": "Información_Anuncio"},
                    "width": "35vw",  # Mucho más ancha
                    "whiteSpace": "normal"
                }
            ],
            style_header={
                "backgroundColor": "#5a7a91",
                "color": "white",
                "fontWeight": "bold"
            },
            page_action="none"  # 🔥 Elimina paginación
        )
    ], className="p-3 bg-light rounded-3 contenido-sub-pestana", style={"flexGrow": 1, "display": "flex", "flexDirection": "column", "height": "100%"})
