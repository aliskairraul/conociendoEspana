from pathlib import Path
import json
import polars as pl
import math


capitales_lista = ['27028 Lugo', '42173 Soria', '25120 Lleida', '33044 Oviedo', '14021 Córdoba', '29067 Málaga', '28079 Madrid', '30030 Murcia',
                   '06015 Badajoz', '20069 Donostia/San Sebastián', '40194 Segovia', '43148 Tarragona', '21041 Huelva', '17079 Girona', '04013 Almería',
                   '23050 Jaén', '39075 Santander', '10037 Cáceres', '32054 Ourense', '22125 Huesca', '46250 València', '01059 Vitoria-Gasteiz',
                   '47186 Valladolid', '18087 Granada', '08019 Barcelona', '49275 Zamora', '31201 Pamplona/Iruña', '24089 León', '41091 Sevilla',
                   '03014 Alacant/Alicante', '02003 Albacete', '15030 Coruña, A', '36038 Pontevedra', '13034 Ciudad Real', '11012 Cádiz', '26089 Logroño',
                   '50297 Zaragoza', '37274 Salamanca', '45168 Toledo', '05019 Ávila', '16078 Cuenca', '09059 Burgos', '44216 Teruel', '48020 Bilbao',
                   '12040 Castelló de la Plana', '34120 Palencia', '19130 Guadalajara', '51001 Ceuta', '52001 Melilla', '35016 Palmas de Gran Canaria, Las',
                   '38038 Santa Cruz de Tenerife', '07040 Palma']


provincias = ['Total Nacional', '01 Araba/Álava', '02 Albacete', '03 Alicante/Alacant', '04 Almería', '05 Ávila', '06 Badajoz', '07 Balears, Illes',
              '08 Barcelona', '09 Burgos', '10 Cáceres', '11 Cádiz', '12 Castellón/Castelló', '13 Ciudad Real', '14 Córdoba', '15 Coruña, A', '16 Cuenca',
              '17 Girona', '18 Granada', '19 Guadalajara', '20 Gipuzkoa', '21 Huelva', '22 Huesca', '23 Jaén', '24 León', '25 Lleida', '26 Rioja, La',
              '27 Lugo', '28 Madrid', '29 Málaga', '30 Murcia', '31 Navarra', '32 Ourense', '33 Asturias', '34 Palencia', '35 Palmas, Las', '36 Pontevedra',
              '37 Salamanca', '38 Santa Cruz de Tenerife', '39 Cantabria', '40 Segovia', '41 Sevilla', '42 Soria', '43 Tarragona', '44 Teruel', '45 Toledo',
              '46 Valencia/València', '47 Valladolid', '48 Bizkaia', '49 Zamora', '50 Zaragoza', '51 Ceuta', '52 Melilla']

opciones_provincia = ['Total Nacional', '01 Araba/Álava', '02 Albacete', '03 Alicante/Alacant', '04 Almería', '05 Ávila', '06 Badajoz',
                      '07 Balears, Illes', '08 Barcelona', '09 Burgos', '10 Cáceres', '11 Cádiz', '12 Castellón/Castelló', '13 Ciudad Real',
                      '14 Córdoba', '15 Coruña, A', '16 Cuenca', '17 Girona', '18 Granada', '19 Guadalajara', '20 Gipuzkoa', '21 Huelva',
                      '22 Huesca', '23 Jaén', '24 León', '25 Lleida', '26 Rioja, La', '27 Lugo', '28 Madrid', '29 Málaga', '30 Murcia',
                      '31 Navarra', '32 Ourense', '33 Asturias', '34 Palencia', '35 Palmas, Las', '36 Pontevedra', '37 Salamanca',
                      '38 Santa Cruz de Tenerife', '39 Cantabria', '40 Segovia', '41 Sevilla', '42 Soria', '43 Tarragona', '44 Teruel', '45 Toledo',
                      '46 Valencia/València', '47 Valladolid', '48 Bizkaia', '49 Zamora', '50 Zaragoza', '51 Ceuta', '52 Melilla']

comunidades = ['01 Andalucía', '02 Aragón', '03 Principado de Asturias', '04 Islas Baleares', '05 Canarias', '06 Cantabria', '07 Castilla y León',
               '08 Castilla La Mancha', '09 Cataluña', '10 Comunidad de Valencia', '11 Extremadura', '12 Galicia', '13 Comunidad de Madrid',
               '14 Región de Murcia', '15 Comunidad Foral de Navarra', '16 País Vasco', '17 La Rioja', '18 Ceuta', '19 Mellila']

tipo_comunidad_ciudad = ['Comunidad Autónoma', 'Comunidad Autónoma', 'Comunidad Autónoma', 'Comunidad Autónoma', 'Comunidad Autónoma', 'Comunidad Autónoma',
                         'Comunidad Autónoma', 'Comunidad Autónoma', 'Comunidad Autónoma', 'Comunidad Autónoma', 'Comunidad Autónoma', 'Comunidad Autónoma',
                         'Comunidad Autónoma', 'Comunidad Autónoma', 'Comunidad Autónoma', 'Comunidad Autónoma', 'Comunidad Autónoma', 'Ciudad Autónoma',
                         'Ciudad Autónoma']

data_tabla_comunidades = {"Comunidad": comunidades, "Tipo": tipo_comunidad_ciudad}


def cargar_json(ruta: Path) -> dict:
    with ruta.open("r", encoding="utf-8") as f:
        archivo = json.load(f)
    return archivo


def guardar_json(archivo: dict, ruta: Path) -> None:
    with ruta.open("w", encoding="utf-8") as f:
        json.dump(archivo, f, indent=4)


def ubicar_provincia_ine(cadena: str, diccionario: dict):
    for provincia in diccionario.keys():
        if cadena in diccionario[provincia]:
            return provincia
    return "No Encontrada"


def empleos_por_provincia(provincia_ine: str, df: pl.DataFrame) -> int:
    mask = df['Provincia_Ine'] == provincia_ine
    return df.filter(mask).shape[0]


def extrae_empleos_provincia(provincia_ine: str, df: pl.DataFrame) -> pl.DataFrame:
    mask = df['Provincia_Ine'] == provincia_ine
    df_filtrado = df.filter(mask)

    sin_data = ["Sin Data", "Sin data"]
    columnas = ['Localidad', 'Salario', 'Empresa', 'Modalidad', 'Tipo_Contrato', 'Tipo_Jornada', 'Experiencia', 'Requisitos']
    df_filtrado = df_filtrado.with_columns([
        pl.struct(columnas).map_elements(lambda fila: " | ".join(
            [f"{col}: {fila[col]}" for col in columnas if fila[col] not in sin_data]
        ), return_dtype=pl.String).alias("Información_Anuncio")
    ])
    columnas_mostrar = ['Fecha', 'Oferta_Empleo', 'Plataforma', 'Información_Anuncio']
    df_filtrado = df_filtrado.with_columns(pl.col("Fecha").cast(pl.Date).alias("Fecha"))
    df_filtrado = df_filtrado.select(columnas_mostrar)

    return df_filtrado


def distancia_haversine(lat1, lon1, lat2, lon2):
    """
    Calcula la distancia entre dos localidades dadas sus latitudes y longitudes.

    Parámetros:
    lat1 (float): Latitud de la primera localidad (en grados).
    lon1 (float): Longitud de la primera localidad (en grados).
    lat2 (float): Latitud de la segunda localidad (en grados).
    lon2 (float): Longitud de la segunda localidad (en grados).

    Retorna:
    float: Distancia entre las dos localidades en kilómetros.
    """
    # Radio de la Tierra en kilómetros
    radio_tierra = 6371

    # Convertir grados a radianes
    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)

    # Diferencias entre latitudes y longitudes
    delta_lat = lat2_rad - lat1_rad
    delta_lon = lon2_rad - lon1_rad

    # Fórmula de Haversine
    a = math.sin(delta_lat / 2) ** 2 + math.cos(lat1_rad) * \
        math.cos(lat2_rad) * math.sin(delta_lon / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    distancia = radio_tierra * c

    return distancia


def devolver_lat_lon_seleccionada(df: pl.DataFrame, municipio: str) -> tuple[float, float]:
    mask = df['Municipio'] == municipio
    filtrado = df.filter(mask)
    return filtrado["Latitud"][0], filtrado["Longitud"][0]


def distancia_haversine_con_parcial(coordenadas_df: dict, capital_seleccionada: str, df_capitales: pl.DataFrame) -> float:
    lat2 = coordenadas_df["Latitud"]
    lon2 = coordenadas_df["Longitud"]
    lat1, lon1 = devolver_lat_lon_seleccionada(df=df_capitales, municipio=capital_seleccionada)

    # Radio de la Tierra en kilómetros
    radio_tierra = 6371

    # Convertir grados a radianes
    lat1_rad = math.radians(lat1)
    lon1_rad = math.radians(lon1)
    lat2_rad = math.radians(lat2)
    lon2_rad = math.radians(lon2)

    # Diferencias entre latitudes y longitudes
    delta_lat = lat2_rad - lat1_rad
    delta_lon = lon2_rad - lon1_rad

    # Fórmula de Haversine
    a = math.sin(delta_lat / 2) ** 2 + math.cos(lat1_rad) * \
        math.cos(lat2_rad) * math.sin(delta_lon / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    distancia = radio_tierra * c

    return distancia


'''
  Crear el círculo
    theta = np.linspace(0, 2 * np.pi, 100)
    # 1 grado de latitud ~ 111 km
    circle_lat = latitud + (km / 111) * np.cos(theta)
    circle_lon = longitud + (km / (111 * np.cos(np.radians(latitud)))) * np.sin(theta)

 # Dibujando el circulo
 fig.add_trace(go.Scattermapbox(
        lat=circle_lat,
        lon=circle_lon,
        mode='lines',
        fill='toself',
        fillcolor='rgba(0, 0, 255, 0.1)',  # Color de la sombra
        line=dict(color='blue')
    ))

# Añadir puntos rojos para las recomendaciones
    fig.add_trace(go.Scattermapbox(
        lat=recomendaciones['Latitud'],
        lon=recomendaciones['Longitud'],
        mode='markers',
        marker=dict(size=8, color='red'),
        text=recomendaciones['hover_text'],
        hoverinfo='text'
    ))

# Otros
fig.update_layout(mapbox_style="open-street-map")
    fig.update_layout(margin={"r": 0, "t": 0, "l": 0, "b": 0})
    fig.update_layout(
        hoverlabel=dict(
            font_size=16,
            font_color="white",
            # bgcolor="black"
        ),
        showlegend=False
    )

    fig.update_layout(clickmode='event+select')

    fig.update_layout(mapbox_zoom=8)
    config = {'displayModeBar': False}
    mapa_estado = dcc.Graph(id='mapa_estado',
                            figure=fig,
                            config=config,
                            style={'width': '100%', 'height': '100%'})

    return mapa_estado

'''
