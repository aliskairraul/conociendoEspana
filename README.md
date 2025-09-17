# 📊 Un Poco de España

Una aplicación web interactiva desarrollada con [Dash](https://dash.plotly.com/) y [Plotly](https://plotly.com/python/), que permite explorar datos socioeconómicos y oportunidades laborales en distintas regiones de España. Está diseñada para facilitar decisiones informadas, especialmente útil para quienes consideran mudarse o migrar a España.

## 🚀 Características Principales

La aplicación cuenta con una barra de navegación con cuatro pestañas principales:

1. **🏠 Home**
   - Bienvenida al usuario.
   - Breve descripción de las funcionalidades disponibles en la app.

2. **📈 Información General**
   - Datos sobre Comunidades Autónomas, Provincias y Localidades Capitales.
   - Sectores económicos y su participación en el empleo.
   - Tasas de paro segmentadas por grupo de edad y sexo.

3. **🗺️ Mapa de Cercanías**
   - Mapa interactivo para explorar localidades cercanas a las capitales provinciales.
   - Ideal para identificar zonas con potencial de vivienda más accesible, pero cercanas a esa capital de Provincia donde ubique un empleo.

4. **💼 Mapa de Empleos**
   - Visualización de empleos publicados en los últimos 21 días.
   - Datos extraídos de Randstad, Tecnoempleo y Trabajos.com.
   - Filtro por provincia para facilitar la búsqueda.

## 🧠 Estructura del Proyecto

```
root/
│   app.py
│
├── assets/
│   ├── styles.css
│   └── imagen_home.png
│
├── components/
│   └── Componentes individualizados de cada sección
│
├── data/
│   └── Archivos de datos necesarios para la app
│       Nota: La data de empleos se obtiene de una fuente externa al iniciar la app
│
├── functions/
│   └── Callbacks y lógica de interacción
│
└── utils/
    └── Variables y funciones auxiliares
```

## 📦 Requisitos

Antes de ejecutar la aplicación, asegúrate de tener instalado:

- Python 3.8+
- Dash
- Plotly
- Polars
- Pandas
- Requests
- Pyarrow
- tzdata

## Instalación rápida:
```bash
pip install -r requirements.txt
Luego abre tu navegador en http://127.0.0.1:8050/.
```


## 📡 Fuentes de Datos
- Ine España
- Randstad
- Tecnoempleo
- Trabajos.com


## 🌐 Despliegue
- https://huggingface.co/spaces/aliskairraul/unPocoDeEspana


## ✒️ Autor
- Aliskair Rodríguez
- aliskairraul@gmail.com
- https://aliskairraul.github.io
- https://www.linkedin.com/in/aliskair-rodriguez-782b3641/

