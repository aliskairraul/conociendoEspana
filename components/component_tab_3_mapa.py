import polars as pl
import plotly.graph_objects as go
import numpy as np


# OJO MAPA TAB3 CERCANIAS
def renderizar_mapa_tab3(df_capitales: pl.DataFrame,
                         df_mapa: pl.DataFrame,
                         capital_seleccionada: str,
                         mostrar_localidades_hab_kms: bool,
                         km_circulo: float,
                         lat_seleccionada: float,
                         lon_seleccionada: float,
                         mostrar_selecc_estrella: bool) -> go.Figure:
    latitudes = df_capitales.select("Latitud").to_series().to_list()
    longitudes = df_capitales.select("Longitud").to_series().to_list()

    latitud_centrar = 40
    longitud_centrar = -3.2
    zoom_mapa = 5.45

    textos_hover_localidades_circulo = [
        f"<b>Comunidad:</b> {row['Comunidad']}<br>"
        f"<b>Provincia:</b> {row['Provincia']}<br>"
        f"<b>Localidad:</b> <b>{row['Municipio']}</b><br>"
        f"<b>Altitud:</b> {format(row['Altitud'], ',').replace(',', '.')} metros<br>"
        f"<b>Habitantes:</b> {format(row['Habitantes'], ',').replace(',', '.')}<br>"
        for row in df_mapa.to_dicts()
    ]

    textos_hover = [
        f"<b>Comunidad:</b> {row['Comunidad']}<br>"
        f"<b>Provincia:</b> {row['Provincia']}<br>"
        f"<b>Capital:</b> <b>{row['Municipio']}</b><br>"
        f"<b>Altitud:</b> {format(row['Altitud'], ',').replace(',', '.')} metros<br>"
        f"<b>Habitantes:</b> {format(row['Habitantes'], ',').replace(',', '.')}<br>"
        for row in df_capitales.to_dicts()
    ]

    # Crear figura con Scattermap (MapLibre)
    fig = go.Figure(go.Scattermap(
        lat=latitudes,
        lon=longitudes,
        mode="markers",
        marker=dict(
            size=7,
            color="blue"
        ),
        text=textos_hover,
        hovertemplate="%{text}<extra></extra>",
        hoverlabel=dict(
            bgcolor="white",
            font=dict(color="black", size=14)
        )
    ))

    # Si el usuario seleccionó una capital en el Mapa se Pinta de color Crimson ese punto
    if lat_seleccionada != 0 and lon_seleccionada != 0:
        fig.add_trace(go.Scattermap(
            lat=[lat_seleccionada],
            lon=[lon_seleccionada],
            mode="markers",
            marker=dict(
                size=8,
                color="red",
                # symbol="star"  # Opcional: puedes usar "circle", "star", "x", etc.
            ),
            text=[f"<b>Localidad seleccionada:</b> {capital_seleccionada}"],
            hovertemplate="%{text}<extra></extra>",
            hoverlabel=dict(
                bgcolor="crimson",
                font=dict(color="white", size=14)
            ),
            name="Seleccionada"
        ))

    # Si el usuario hace click en el boton de los radioitems (selecciono rango de distancias y habitantes)
    if mostrar_localidades_hab_kms:
        # Crear el círculo
        theta = np.linspace(0, 2 * np.pi, 100)
        # 1 grado de latitud ~ 111 km
        circle_lat = lat_seleccionada + (km_circulo / 111) * np.cos(theta)
        circle_lon = lon_seleccionada + (km_circulo / (111 * np.cos(np.radians(lat_seleccionada)))) * np.sin(theta)

        # Dibujando el circulo
        fig.add_trace(go.Scattermap(
            lat=circle_lat,
            lon=circle_lon,
            mode='lines',
            fill='toself',
            fillcolor='rgba(0, 0, 255, 0.1)',  # Color de la sombra
            line=dict(color='blue')
        ))
        # Añadir puntos de las localidades encontradas en el rango de Kilometros y con el Rango de Habitantes
        fig.add_trace(go.Scattermap(
            lat=df_mapa['Latitud'],
            lon=df_mapa['Longitud'],
            mode='markers',
            marker=dict(size=5, color='red'),
            text=textos_hover_localidades_circulo,
            hovertemplate="%{text}<extra></extra>",
            hoverlabel=dict(
                bgcolor="white",
                font=dict(color="black", size=14)
            )
        ))
        latitud_centrar = lat_seleccionada
        longitud_centrar = lon_seleccionada
        zoom_mapa = 7

    # Si el usuario desea ubicar una localidad del listado en el Dropdown
    if mostrar_selecc_estrella:
        lat_estrella = df_mapa['Latitud'].to_list()[0]
        lon_estrella = df_mapa['Longitud'].to_list()[0]
        fig.add_trace(go.Scattermap(
            lat=df_mapa['Latitud'],
            lon=df_mapa['Longitud'],
            mode='markers',
            marker=dict(size=7, color='red', symbol="star"),
            text=textos_hover_localidades_circulo,
            hovertemplate="%{text}<extra></extra>",
            hoverlabel=dict(
                bgcolor="white",
                font=dict(color="black", size=14)
            )
        ))
        fig.add_trace(go.Scattermap(
            lat=[lat_seleccionada, lat_estrella],
            lon=[lon_seleccionada, lon_estrella],
            mode='lines',
            line=dict(color='orange', width=2),  # Puedes cambiar estilo
            name="Conexión",
            hoverinfo='skip'
        ))

    fig.update_layout(
        map_style="carto-positron",
        map_zoom=zoom_mapa,
        map_center={"lat": latitud_centrar, "lon": longitud_centrar},
        margin={"r": 0, "t": 0, "l": 0, "b": 0},
        showlegend=False
    )
    return fig
