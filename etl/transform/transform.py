
# Importar función de extracción existente
from etl.extract.extract import read_xlsx
from etl.transform.elimination import (
	delete_null_id,
	delete_null_customer_id,
	delete_negative_quantity,
	delete_negative_unit,
	delete_duplicates
)
from etl.transform.transformation import convert_invoicedate_datetime
import yaml

def show_dataframe(file_path=None, config=None):
	if file_path:
		df = read_xlsx(file_path)
	elif config and isinstance(config, dict):
		raw = config.get("data", {}).get("raw_excel")
		if raw:
			df = read_xlsx(raw)
		else:
			raise ValueError("`config` no contiene 'data.raw_excel'.")
	else:
		raise ValueError("Se requiere `file_path` o `config` con 'data.raw_excel'.")

	return df

def display_dataframe_info(df, rows: int = 5):
	print(f"\n{'='*60}")
	print(f"INFORMACIÓN GENERAL")
	print(f"{'='*60}")
	print(f"Dimensiones: {df.shape[0]} filas, {df.shape[1]} columnas")
	print(f"\n{'='*60}")
	print(f"PRIMERAS {rows} FILAS")
	print(f"{'='*60}")
	print(df.head(rows))
	print(f"\n{'='*60}")
	print(f"TIPOS DE DATOS E INFO")
	print(f"{'='*60}")
	df.info()


def create_total_price(df):
	df["TotalPrice"]=df["Quantity"]*df["UnitPrice"]
	return df

def create_column_year(df):
	df["Year"]= df["InvoiceDate"].dt.year
	return df

def create_column_month(df):
	df["Month"]= df["InvoiceDate"].dt.month
	return df

def create_column_day_of_week(df):
	df["DayOfWeek"]= df["InvoiceDate"].dt.dayofweek
	return df

