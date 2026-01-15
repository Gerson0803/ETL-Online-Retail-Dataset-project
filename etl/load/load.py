


def load_data(dataframe):
    """
    Carga los datos transformados en el destino final.
    """
    import os
    # Crear directorio si no existe
    output_dir = "Data/processed"
    os.makedirs(output_dir, exist_ok=True)
    
    print("Cargando datos...")
    filepath = os.path.join(output_dir, "online_retail_cleaned.csv")
    dataframe.to_csv(filepath, index=False)
    print(f"Dataframe limpio guardado exitosamente en: {filepath}")
    return "Yes"
    
def aggregation_by_client(df):
    import os
    # Crear directorio si no existe
    output_dir = "Data/processed"
    os.makedirs(output_dir, exist_ok=True)
    
    filepath = os.path.join(output_dir, "Customer_summary.csv")
    df.to_csv(filepath, index=False)
    print(f"Agregaciones por cliente guardadas en: {filepath}")
