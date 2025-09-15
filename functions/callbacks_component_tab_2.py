from dash import Dash, Input, Output, State, callback, dash, ctx, html
from dash.exceptions import PreventUpdate
import polars as pl
import plotly.express as px
import numpy as np
from components.component_tab_2 import component_tab_2
from components.component_tab_2_comunidades import generar_tabla_comunidades
from components.component_tab_2_localidades import generar_tabla_localidades
from components.component_tab_2_provincias import generar_tabla_provincias
from components.component_tab_2_siglas import generar_tabla_siglas
from components.component_tab_2_pie_sector import component_tab_2_pie_sector
from components.component_tab_2_bar_sector import component_tab_2_bar_sector
from components.component_tab_2_paro_empleo_act_provincia import component_tab_2_paro_empleo_act_provincia
from components.component_tab_2_etario import component_tab_2_etario


#  Logica del Manejo del Carrusel Simulado de Componentes   *********************************************************************************************
def component_tab_2_comunidades():
    return html.Div(generar_tabla_comunidades())


def component_tab_2_provincias():
    from functions.callbacks_cargarData_cerrarModal import cargar_data
    df_provincias = pl.DataFrame(cargar_data(0)[8])
    return html.Div(generar_tabla_provincias(df_provincias=df_provincias))


def component_tab_2_localidades():
    from functions.callbacks_cargarData_cerrarModal import cargar_data
    df_municipios = pl.DataFrame(cargar_data(0)[1])
    return html.Div(generar_tabla_localidades(df_municipios=df_municipios))


def component_tab_2_siglas():
    from functions.callbacks_cargarData_cerrarModal import cargar_data
    df_siglas = pl.DataFrame(cargar_data(0)[7])
    return html.Div(generar_tabla_siglas(data_siglas=df_siglas))


items_tab2 = [
    component_tab_2_comunidades(),
    component_tab_2_provincias(),
    component_tab_2_localidades(),
    component_tab_2_siglas(),
    component_tab_2_pie_sector(),
    component_tab_2_bar_sector(),
    component_tab_2_paro_empleo_act_provincia(),
    component_tab_2_etario()
]


# 🧠 Callback para manejar la navegación del carrusel
@callback(
    Output("contenido-tab2", "children"),
    Output("store-indice-tab2", "data"),
    Input("btn-siguiente-tab2", "n_clicks"),
    Input("btn-anterior-tab2", "n_clicks"),
    State("store-indice-tab2", "data"),
    State("tabs", "active_tab")
)
def update_carrusel(n_clicks_siguiente, n_clicks_anterior, indice_actual, active_tab):
    if active_tab != "tab-2":
        return "", 0

    nuevo_indice = 0
    trigger_id = ctx.triggered_id
    num_items = len(items_tab2)

    if trigger_id == "tabs":
        nuevo_indice = 0
    elif trigger_id == "btn-siguiente-tab2":
        nuevo_indice = (indice_actual + 1) % num_items
    elif trigger_id == "btn-anterior-tab2":
        nuevo_indice = (indice_actual - 1 + num_items) % num_items
    else:
        return component_tab_2_comunidades(), 0

    return items_tab2[nuevo_indice], nuevo_indice
# ****************************************************************************************************************************************************


# Maneja el DropDaow del Grafico Pie de los Sectores Economicos Por Provincia   *********  ************************************************************
@callback(
    Output("dropdown-provincia-pie", "options"),
    Input("store-df-empleo-sector-provincia-tab2", "data")
)
def cargar_opciones_dropdown_pie_sectores(data):
    df = pl.DataFrame(data)
    provincias = df["Provincias"].unique().to_list()
    provincias.sort()
    return [{"label": p, "value": p} for p in provincias]


# Crea el Grafico Pie de los Sectores Economicos Por Comunidad Autonoma
@callback(
    Output("grafico-pie-sector", "figure"),
    Input("btn-seleccionar-provincia-pie", "n_clicks"),
    # Input("btn-limpiar-provincia-pie", "n_clicks"),
    State("dropdown-provincia-pie", "value"),
    State("store-df-empleo-sector-provincia-tab2", "data")
)
def actualizar_grafico(n_clicks_seleccionar, provincia_seleccionada, data):
    trigger = ctx.triggered_id
    df = pl.DataFrame(data)

    # if trigger == "btn-limpiar-provincia-pie" or not trigger:
    if not trigger:
        provincia_seleccionada = "Total Nacional"
        # return px.pie(names=["Sin datos"], values=[1], title="Seleccione una provincia")

    df_filtrado = df.filter(pl.col("Provincias") == provincia_seleccionada)

    if df_filtrado.is_empty():
        return px.pie(names=["Sin datos"], values=[1], title="Sin información disponible")

    df_filtrado = df_filtrado.with_columns([
        pl.col("Total").str.replace(",", ".").cast(pl.Float64)
    ])

    df_pd = df_filtrado.to_pandas()
    total_sum = df_pd["Total"].sum()
    porcentajes = df_pd["Total"] / total_sum * 100
    # Determinar posición del texto según porcentaje
    text_positions = np.where(porcentajes < 3, "outside", "inside")

    # ✅ Colores fijos por sector
    sectores = df_filtrado["Sector económico"].to_list()
    sectores.sort()

    color_map = {
        "Agricultura": "#00CC96",
        "Construcción": "#AB63FA",
        "Industria": "#EF553B",
        "Servicios": "#636EFA",
        "Parados que buscan primer empleo o han dejado su último empleo hace más de 1 año": "#FFA15A"
    }

    fig = px.pie(
        df_pd,
        names="Sector económico",
        values="Total",
        title=f"Distribución en {provincia_seleccionada}",
        color="Sector económico",
        color_discrete_map=color_map
    )
    fig.update_traces(textposition=text_positions, textinfo='percent')
    fig.update_layout(margin=dict(t=40, b=20, l=20, r=20))

    return fig
# *********************************************************************************************************************************************************


# Maneja la Logica del componente Bar-Sector  ***************************************************************************************************************
@callback(
    Output("grafico-bar-sector", "figure"),
    Input("btn-confirmar-bar", "n_clicks"),
    State("dropdown-sector-bar", "value"),
    State("dropdown-rango-bar", "value"),
    State("store-df-empleo-sector-provincia-tab2", "data"),
    State("store-df-resumen-prov-com", "data")
)
def actualizar_grafico_barras(n_clicks_confirmar, sector, rango, data, resumen_prov_com):
    trigger = ctx.triggered_id
    df = pl.DataFrame(data)
    df_resumen = pl.DataFrame(resumen_prov_com)
    df_resumen.columns = ['Provincias', 'Comunidad']

    if not trigger:
        sector = "Industria"
        rango = "5 Mayores y Menores"

    df_filtrado = df.filter(pl.col("Sector económico") == sector)
    df_filtrado = df_filtrado.with_columns(
        pl.when(pl.col("Total").str.strip_chars() == "..")
        .then(pl.lit("0.0"))
        .otherwise(pl.col("Total"))
        .alias("Total")
    )
    df_filtrado = df_filtrado.with_columns([
        pl.col("Total").str.replace(",", ".").cast(pl.Float64)
    ])

    # Separar Total Nacional
    df_total_nacional = df_filtrado.filter(pl.col("Provincias") == "Total Nacional")
    df_provincias = df_filtrado.filter(pl.col("Provincias") != "Total Nacional")

    if rango == "Todos":
        df_final = df_provincias
    else:
        n = 5 if "5" in rango else 10
        df_menores = df_provincias.sort("Total").head(n)
        df_mayores = df_provincias.sort("Total", descending=True).head(n)
        df_final = pl.concat([df_menores, df_mayores])

    df_final = pl.concat([df_final, df_total_nacional])
    df_final = df_final.sort("Total")
    # 🔗 Agregar Comunidad Autónoma
    df_final = df_final.join(df_resumen, on="Provincias", how="left")

    # 🎨 Colores personalizados
    color_map = {prov: "#636EFA" for prov in df_final["Provincias"].to_list()}
    color_map["Total Nacional"] = "#FFD700"  # Dorado

    # 🧠 Texto con símbolo de porcentaje
    df_final = df_final.with_columns([
        pl.col("Total").round(1)
    ])
    df_final_pd = df_final.to_pandas()
    df_final_pd["Texto"] = df_final_pd["Total"].map(lambda x: f"{x:.1f} %")

    fig = px.bar(
        df_final_pd,
        x="Total",
        y="Provincias",
        orientation="h",
        title=f"Comparativa de Provincias - {sector}",
        text="Texto",
        # text=df_final_pd["Total"].map(lambda x: f"{x:.1f} %"),
        # text_auto=".1f",
        color="Provincias",
        # color_discrete_sequence=px.colors.qualitative.Plotly
        color_discrete_map=color_map,
        hover_data={"Comunidad": True, "Total": True}
    )

    fig.update_traces(
        textposition="outside",
        textfont=dict(size=12)
    )

    fig.update_layout(
        yaxis=dict(title=""),
        xaxis=dict(title=None),
        margin=dict(t=0, b=0, l=20, r=20),
        # height=700,
        showlegend=False
    )

    return fig
#  ********************************************************************************************************************************************************


# Maneja la Logica del Componente Paro - Empleo - Actividad por Provincia  ********************************************************************************
@callback(
    Output("grafico-barra-tab2", "figure"),
    Input("btn-confirmar-paro-empleo-actividad-tab2", "n_clicks"),
    State("dropdown-sexo-paro-empleo-actividad-tab2", "value"),
    State("dropdown-tasa-paro-empleo-actividad-tab2", "value"),
    State("store-df-paro-empleo-actividad-tab2", "data"),
    State("store-df-resumen-prov-com", "data")
)
def actualizar_grafico_paro_empleo_actividad(n_clicks, sexo, tasa, data_paro_empleo, data_resumen):
    df = pl.DataFrame(data_paro_empleo)
    df_resumen = pl.DataFrame(data_resumen)
    df_resumen.columns = ['Provincias', 'Comunidad']

    # Filtrar por sexo y tasa
    df_filtrado = df.filter(
        (pl.col("Sexo") == sexo) & (pl.col("Tasas") == tasa)
    )
    df_filtrado = df_filtrado.with_columns(
        pl.when(pl.col("Total").str.strip_chars() == "..")
        .then(pl.lit("0.0"))
        .otherwise(pl.col("Total"))
        .alias("Total")
    )
    df_filtrado = df_filtrado.with_columns([
        pl.col("Total").str.replace(",", ".").cast(pl.Float64)
    ])
    min_val = df_filtrado["Total"].min() * 0.9
    max_val = df_filtrado["Total"].max() / 0.9

    # Join con comunidades
    df_joined = df_filtrado.join(df_resumen, on="Provincias", how="left")

    # Etiquetas para el eje X
    def abreviar(prov):
        if prov == "Total Nacional":
            return "TN"
        return prov[:2]

    df_joined = df_joined.with_columns([
        pl.col("Provincias").map_elements(abreviar, return_dtype=pl.String).alias("Etiqueta"),
        pl.col("Provincias").alias("Provincia_Nombre"),
        pl.col("Comunidad").fill_null("Total Nacional")
    ])
    df_joined = df_joined.sort(["Total"])

    # Colores personalizados
    colores = ["#FFD700" if p == "Total Nacional" else "#636EFA" for p in df_joined["Provincia_Nombre"]]
    fig = px.bar(
        df_joined.to_pandas(),
        x="Etiqueta",
        y="Total",
        hover_data={
            "Provincia_Nombre": True,
            "Comunidad": True,
            "Tasas": True,
            "Sexo": True,
            "Total": True,
            "Etiqueta": False
        },
        labels={"Total": "Valor", "Etiqueta": "Provincia"},
        title=""
    )

    yaxis_title = f"{tasa} ({sexo})"
    fig.update_traces(marker_color=colores)
    fig.update_layout(
        margin={"t": 20, "b": 40, "l": 20, "r": 20},
        xaxis_title="",
        yaxis_title=yaxis_title,
        plot_bgcolor="white"
    )
    fig.update_yaxes(range=[min_val, max_val])

    return fig
#  ********************************************************************************************************************************************************


# Maneja la Logica del Componente Paro por Comunidad y Grupo Etario  **************************************************************************************
@callback(
    Output("grafico-etario-tab2", "figure"),
    Input("btn-confirmar-etario-tab2", "n_clicks"),
    State("dropdown-sexo-etario-tab2", "value"),
    State("dropdown-edad-etario-tab2", "value"),
    State("store-df-paro-comunidad-etario-tab2", "data")
)
def actualizar_grafico_etario(n_clicks, sexo, edad, data_etario):
    df = pl.DataFrame(data_etario)

    # Filtrar por sexo y edad
    df_filtrado = df.filter(
        (pl.col("Sexo") == sexo) & (pl.col("Edad") == edad)
    )

    # Limpiar valores ".." y convertir a float
    df_filtrado = df_filtrado.with_columns(
        pl.when(pl.col("Total").str.strip_chars() == "..")
        .then(pl.lit("0.0"))
        .otherwise(pl.col("Total"))
        .alias("Total")
    )
    df_filtrado = df_filtrado.with_columns([
        pl.col("Total").str.replace(",", ".").cast(pl.Float64)
    ])
    df_filtrado = df_filtrado.sort(['Total'])

    # Escala personalizada
    min_val = df_filtrado["Total"].min() * 0.9
    max_val = df_filtrado["Total"].max() / 0.9

    # Colores personalizados
    colores = [
        "#FFD700" if c == "Total Nacional" else "#636EFA"
        for c in df_filtrado["Comunidades y Ciudades Autónomas"]
    ]

    fig = px.bar(
        df_filtrado.to_pandas(),
        y="Comunidades y Ciudades Autónomas",
        x="Total",
        orientation="h",
        hover_data={
            "Comunidades y Ciudades Autónomas": True,
            "Sexo": True,
            "Edad": True,
            "Total": True
        },
        labels={"Total": "Valor", "Comunidades y Ciudades Autónomas": "Comunidad"},
        title=""
    )

    fig.update_traces(marker_color=colores)
    fig.update_layout(
        margin={"t": 20, "b": 40, "l": 100, "r": 20},
        xaxis_title=f"{edad} ({sexo})",
        yaxis_title="",
        plot_bgcolor="white"
    )
    fig.update_xaxes(range=[min_val, max_val])

    return fig
#  ********************************************************************************************************************************************************
