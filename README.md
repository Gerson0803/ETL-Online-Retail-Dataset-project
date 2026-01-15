# ETL Project for Online Retail Dataset

## Descripción del Proyecto

Este proyecto implementa un proceso ETL (Extract, Transform, Load) completo para el dataset de Online Retail. El objetivo es extraer datos crudos, limpiarlos, transformarlos y cargarlos en un formato limpio listo para análisis.

## Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

## Instalación

1. Clona o descarga este repositorio:
```bash
git clone <repositorio-url>
cd "Proyecto ETL - Online Retail Dataset"
```

2. Crea un entorno virtual (recomendado):
```bash
python -m venv venv
```

3. Activa el entorno virtual:
   - En Windows:
   ```bash
   venv\Scripts\activate
   ```
   - En macOS/Linux:
   ```bash
   source venv/bin/activate
   ```

4. Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Estructura del Proyecto

```
Proyecto ETL - Online Retail Dataset/
├── etl/
│   ├── extract/
│   │   ├── __init__.py
│   │   └── extract.py          # Lógica de extracción de datos
│   ├── transform/
│   │   ├── __init__.py
│   │   └── transform.py        # Lógica de transformación de datos
│   ├── load/
│   │   ├── __init__.py
│   │   └── load.py             # Lógica de carga de datos
│   └── __init__.py
├── config/
│   └── config.yaml             # Configuración del proyecto
├── Data/
│   └── Online Retail.xlsx      # Dataset original
├── logs/                        # Archivos de logging
├── tests/                       # Pruebas unitarias
├── docs/                        # Documentación adicional
├── scripts/
│   └── main.py                 # Script principal para ejecutar el ETL
├── requirements.txt            # Dependencias de Python
├── README.md                   # Este archivo
└── .gitignore                  # Archivos a ignorar en Git
```

## Cómo Ejecutar el ETL

1. Asegúrate de que el entorno virtual esté activado
2. Navega al directorio raíz del proyecto
3. Ejecuta el script principal:
```bash
python scripts/main.py
```

## Fases del Proceso ETL

### Extract (Extracción)
- Lee el dataset de Online Retail desde la carpeta `Data/`
- Valida la estructura y tipos de datos iniciales
- Maneja errores de lectura de archivos

### Transform (Transformación)
- Limpia valores nulos e inválidos
- Convierte tipos de datos según configuración
- Agrega columnas calculadas si es necesario
- Filtra registros irrelevantes

### Load (Carga)
- Guarda los datos transformados en el formato especificado
- Maneja conflictos de datos si es necesario
- Genera logs del proceso

## Configuración

Todos los parámetros de configuración se encuentran en `config/config.yaml`:
- Rutas de archivos de entrada y salida
- Umbrales de limpieza de datos
- Configuración de logging
- Mapeo de columnas

## Logging

Los logs del proceso se generan en la carpeta `logs/`. Puedes modificar el nivel de logging en `config/config.yaml`.

## Troubleshooting

- **Error de archivo no encontrado**: Asegúrate de que el archivo del dataset está en la carpeta `Data/`
- **Error de módulo no encontrado**: Verifica que has instalado las dependencias con `pip install -r requirements.txt`
- **Error de rutas**: Ejecuta el script desde el directorio raíz del proyecto

## Contribuciones

Las contribuciones son bienvenidas. Por favor crea un branch para tus cambios y abre un pull request.

## Licencia

Este proyecto está disponible bajo la licencia MIT.