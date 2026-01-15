"""
Este es el archivo principal para ejecutar el proceso ETL completo.
Deberás importar los módulos de extract, transform y load, configurar el logging (usando la carpeta 'logs/'), y ejecutar las fases en secuencia: extracción, transformación y carga.
Incluye manejo de excepciones globales y opciones para ejecutar fases individuales si es necesario.
"""

import sys
import os
import yaml
import logging
import logging.config

# Agregar el directorio raíz del proyecto al path
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
sys.path.insert(0, project_root)
from etl.transform.transform import (
    show_dataframe, 
    display_dataframe_info,
    create_total_price,
    create_column_year,
    create_column_month, 
    create_column_day_of_week
)
from etl.transform.elimination import (
    delete_null_id,
    delete_null_customer_id, 
    delete_negative_quantity,
    delete_negative_unit,
    delete_duplicates
)
from etl.transform.transformation import (
    convert_invoicedate_datetime,
    convert_customerid_int
)
from etl.load.load import load_data, aggregation_by_client
from etl.transform.aggregation import group_by_customer

def run_etl_process():
    """Ejecutar el proceso ETL completo"""
    try:
        # Cargar configuración
        with open("config/config.yaml", "r") as f:
            config = yaml.safe_load(f)
        
        # Parte 1 extraccion 
        print("=" * 60)
        print("FASE 1: EXTRACCION DE DATOS")
        print("=" * 60)
        df = show_dataframe(config=config)
        display_dataframe_info(df)
        
        # Fase 2: Transformación
        print("\n" + "=" * 60)
        print("FASE 2: TRANSFORMACION DE DATOS") 
        print("=" * 60)
        
        # Aplicar limpieza de datos
        df = delete_null_id(df)
        df = delete_null_customer_id(df)
        df = delete_negative_quantity(df)
        df = delete_negative_unit(df)
        df = delete_duplicates(df)
        
        # Convertir tipos de datos
        df = convert_invoicedate_datetime(df)
        df = convert_customerid_int(df)
        
        # Crear columnas calculadas
        dfcustomer=df.copy()
        df = create_total_price(dfcustomer)
        df = create_column_year(dfcustomer)
        df = create_column_month(dfcustomer)
        df = create_column_day_of_week(dfcustomer)
        
        print(f"\n{'='*60}")
        print("TRANSFORMACIÓN COMPLETADA")
        print(f"{'='*60}")
        print(f"Dimensiones finales: {df.shape[0]} filas, {df.shape[1]} columnas")
        print(f"\nColumnas creadas: {list(df.columns)}")
        print(f"\nPrimeras filas:")
        print(df.head())
        
        # Fase 3: Carga de datos
        print("\n" + "=" * 60)
        print("FASE 3: CARGA DE DATOS")
        print("=" * 60)
        
        # Guardar dataset transformado completo
        load_data(df)
        
        # Crear y guardar agregaciones por cliente
        customer_agg = group_by_customer(df)
        aggregation_by_client(customer_agg)
        
        print("Archivos generados en Data/processed/:")
        print("- online_retail_cleaned.csv (dataset completo transformado)")
        print("- Customer_summary.csv (agregaciones por cliente)")
        
        return df
        
    except Exception as e:
        print(f"Error en el proceso ETL: {str(e)}")
        raise


def setup_logging():
    """Configurar sistema de logging"""
    try:
        with open("config/logging_config.yaml", "r") as f:
            config = yaml.safe_load(f)
        logging.config.dictConfig(config)
    except Exception as e:
        # Fallback básico si no se puede cargar config
        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s"
        )
        logging.warning(f"No se pudo cargar configuración de logging: {e}")


def main():
    """Función principal"""
    # Configurar logging
    setup_logging()
    logger = logging.getLogger(__name__)
    
    logger.info("Iniciando Proceso ETL - Online Retail Dataset")
    
    try:
        df_final = run_etl_process()
        logger.info("Proceso ETL completado exitosamente!")
        return df_final
    except Exception as e:
        logger.error(f"Error fatal en el proceso ETL: {str(e)}")
        raise


if __name__ == "__main__":
    main()