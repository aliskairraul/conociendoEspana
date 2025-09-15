import polars as pl
import plotly.graph_objects as go


# OJO MAPA TAB4 EMPLEOS
def renderizar_mapa_tab4(df_capitales: pl.DataFrame) -> go.Figure:
    latitudes = df_capitales.select("Latitud").to_series().to_list()
    longitudes = df_capitales.select("Longitud").to_series().to_list()

    textos_hover = [
        f"<b>Comunidad:</b> {row['Comunidad']}<br>"
        f"<b>Provincia:</b> {row['Provincia']}<br>"
        f"<b>Capital:</b> <b>{row['Municipio']}</b><br>"
        f"<b>Altitud:</b> {format(row['Altitud'], ',').replace(',', '.')} metros<br>"
        f"<b>Habitantes:</b> {format(row['Habitantes'], ',').replace(',', '.')}<br>"
        f"<b>Empleos en Total Provincia:</b> {row['Cant_Empleos']}"
        for row in df_capitales.to_dicts()
    ]

    # Crear figura con Scattermap (MapLibre)
    fig = go.Figure(go.Scattermap(
        lat=latitudes,
        lon=longitudes,
        mode="markers",
        marker=dict(
            size=10,
            color="crimson"
        ),
        text=textos_hover,
        hovertemplate="%{text}<extra></extra>",
        hoverlabel=dict(
            bgcolor="white",
            font=dict(color="black", size=14)
        )
    ))

    fig.update_layout(
        map_style="carto-positron",
        map_zoom=5.25,
        # map_center={"lat": 40.4, "lon": -3.7},
        map_center={"lat": 40, "lon": -3.3},
        margin={"r": 0, "t": 0, "l": 0, "b": 0}
    )
    return fig
