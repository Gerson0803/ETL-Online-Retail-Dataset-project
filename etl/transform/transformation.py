import pandas as pd
from etl.extract.extract import read_xlsx
from etl.transform.elimination import (
	delete_null_id,
	delete_null_customer_id,
	delete_negative_quantity,
	delete_negative_unit,
	delete_duplicates
)
import yaml


def load_and_clean_data(config_path="config/config.yaml"):
	"""Carga y aplica limpieza de datos básica"""
	with open(config_path, "r") as f:
		config = yaml.safe_load(f)
	
	df = read_xlsx(config["data"]["raw_excel"])
	
	# Aplicar limpieza de datos en orden
	df = delete_null_id(df)
	df = delete_null_customer_id(df)
	df = delete_negative_quantity(df)
	df = delete_negative_unit(df)
	df = delete_duplicates(df)
	
	return df

def convert_invoicedate_datetime(df):
	"""Convierte InvoiceDate a tipo datetime"""
	df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
	return df

def convert_customerid_int(df):
	"""Convierte CustomerID a tipo int"""
	df['CustomerID'] = df['CustomerID'].astype(int)
	return df

if __name__ == "__main__":
	df = load_and_clean_data()
	df = convert_invoicedate_datetime(df)
	df = convert_customerid_int(df)
	
	print(f"\n{'='*60}")
	print("DATAFRAME LIMPIO - LISTO PARA TRANSFORMACIÓN")
	print(f"{'='*60}")
	print(f"Dimensiones: {df.shape[0]} filas, {df.shape[1]} columnas")
	print(f"\nTipos de datos:")
	print(df.dtypes)
	print(f"\nPrimeras filas:")
	print(df.head())
	
	

