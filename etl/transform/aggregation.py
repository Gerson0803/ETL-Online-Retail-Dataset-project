import pandas as pd
from etl.transform.transformation import load_and_clean_data, convert_invoicedate_datetime, convert_customerid_int
from etl.transform.elimination import delete_negative_quantity, delete_negative_unit, delete_duplicates


def create_customer_aggregation(df):
	"""Crea agregación por cliente"""
	# TODO: Implementar lógica de agregación aquí
	pass



def group_by_customer(df):
    # Agrupar por CustomerID y calcular métricas
    df_agg = df.groupby("CustomerID").agg({
        "TotalPrice": "sum",        # TotalPurchases
        "InvoiceNo": "nunique",     # NumberOfOrders
        "Country": lambda x: x.mode()[0]  # País más frecuente
    }).rename(columns={
        "TotalPrice": "TotalPurchases",
        "InvoiceNo": "NumberOfOrders"
    }).reset_index()
    df_agg["AverageOrderValue"] = df_agg["TotalPurchases"] / df_agg["NumberOfOrders"]

    return df_agg


if __name__ == "__main__":
	# Cargar y transformar datos
	df = load_and_clean_data()
	df = convert_invoicedate_datetime(df)
	df = convert_customerid_int(df)
	df = group_by_customer(df)
	

	
    