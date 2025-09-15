import polars as pl
from dash import html, dash_table


def component_tab3_tabla(df: pl.DataFrame) -> html.Div:
    return html.Div([
        dash_table.DataTable(
            columns=[{"name": col, "id": col} for col in df.columns],
            data=df.to_dicts(),
            fixed_rows={"headers": True},
            style_table={
                "height": "100%",
                "overflowY": "auto",
                "overflowX": "auto",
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
                    "if": {"column_id": "Kms"},
                    "width": "1vw",  # ~8% del viewport
                    "textAlign": "center"
                },
                {
                    "if": {"column_id": "Localidad"},
                    "width": "6vw",  # Mucho más angosta
                    "whiteSpace": "normal"
                },
                {
                    "if": {"column_id": "Hab"},
                    "width": "1vw",  # Mucho más ancha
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
    ], className="p-3 bg-light rounded-3 contenido-sub-pestana", style={
        "flexGrow": 1,
        "display": "flex",
        "flexDirection": "column",
        "height": "30vh",
        "maxHeight": "30vh",
        "overflow": "hidden"})


def componente_tabla_vacia() -> html.Div:
    return html.Div([
        html.Div("Sin datos disponibles", style={
            "textAlign": "center",
            "color": "#666",
            "marginTop": "20px"
        })
    ], className="p-3 bg-light rounded-3 contenido-sub-pestana", style={
        "flexGrow": 1,
        "display": "flex",
        "flexDirection": "column",
        "justifyContent": "center",
        "alignItems": "center",
        "height": "30vh",
        "overflow": "hidden"
        # "border": "1px solid #ccc"
    })
