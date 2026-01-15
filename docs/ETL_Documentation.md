# Documentación del Proceso ETL - Online Retail

## Descripción General
Este proyecto implementa un pipeline ETL (Extract, Transform, Load) para procesar datos de ventas de una tienda online, preparando datasets limpios para análisis de comportamiento de clientes.

## Estructura del Proyecto
```
Proyecto ETL - Online Retail Dataset/
├── config/              # Configuración del proyecto
├── Data/               # Datos originales y procesados
├── docs/               # Documentación (esta carpeta)
├── etl/                # Módulos ETL principales
│   ├── extract/        # Extracción de datos
│   ├── transform/      # Transformación de datos
│   └── load/           # Carga de datos
├── logs/               # Registros de ejecución
├── scripts/            # Scripts de ejecución principal
├── tests/              # Pruebas automatizadas
└── requirements.txt    # Dependencias del proyecto
```

## Flujo del ETL

### Fase 1: Extracción (E)
- Lee datos desde `Data/Online Retail.xlsx` o `.csv`
- Valida estructura inicial del dataset

### Fase 2: Transformación (T)
**Limpieza de datos:**
- Elimina filas sin CustomerID
- Elimina transacciones con Quantity ≤ 0
- Elimina transacciones con UnitPrice ≤ 0
- Elimina duplicados

**Transformación de tipos:**
- Convierte InvoiceDate a datetime
- Convierte CustomerID a entero

**Creación de columnas:**
- TotalPrice = Quantity × UnitPrice
- Year, Month, DayOfWeek desde InvoiceDate

**Agregaciones por cliente:**
- TotalPurchases (gasto total)
- NumberOfOrders (facturas únicas)
- AverageOrderValue (ticket promedio)
- Country (más frecuente)

### Fase 3: Carga (L)
- Guarda dataset limpio: `Data/processed/online_retail_cleaned.csv`
- Guarda agregaciones: `Data/processed/Customer_summary.csv`

## Ejecución
```bash
python scripts/main.py
```

## Salida Esperada
- **online_retail_cleaned.csv**: Dataset completo transformado
- **Customer_summary.csv**: Métricas agregadas por cliente
- Logs de ejecución en `logs/`

## Validación
El proceso valida que:
- No haya valores nulos en CustomerID
- Todas las cantidades y precios sean positivos
- Las fechas estén en formato correcto
- Los cálculos sean precisos
- Los archivos se guarden correctamente

## Mantenimiento
- Revisar logs regularmente
- Actualizar pruebas conforme evoluciona el código
- Documentar cambios en esta guía