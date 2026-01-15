import pandas as pd
import os

def read_xlsx(file_path):
    """Lee archivo Excel o CSV según la extensión."""
    try:
        if file_path.endswith('.csv'):
            df = pd.read_csv(file_path)
        else:
            # Si es .xlsx, intenta leer CSV equivalente primero
            csv_path = file_path.replace('.xlsx', '.csv')
            if os.path.exists(csv_path):
                df = pd.read_csv(csv_path)
            else:
                df = pd.read_excel(file_path)
        
        print(f"Archivo leído correctamente: {file_path} — filas: {len(df)}, columnas: {len(df.columns)}")
        return df
    except FileNotFoundError:
        raise FileNotFoundError(f"Error: The file '{file_path}' was not found.")
    except PermissionError:
        raise PermissionError(f"Error: Permission denied when trying to read '{file_path}'.")
    except Exception as e:
        raise Exception(f"An error occurred while reading the file: {str(e)}")
