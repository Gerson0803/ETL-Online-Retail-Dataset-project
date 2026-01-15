
def delete_null_id(df):
	print(f"\n{'='*60}")
	print("ELIMINANDO FILAS CON ID NULL O VACÍOS")
	print(f"{'='*60}")
	print(f"Filas antes: {len(df)}")
	df = df[df['InvoiceNo'].notna() & (df['InvoiceNo'].astype(str).str.strip() != '')]
	print(f"Filas después: {len(df)}")
	return df

def delete_null_customer_id(df):
	print(f"\n{'='*60}")
	print("ELIMINANDO FILAS CON CUSTOMERID NULL")
	print(f"{'='*60}")
	print(f"Filas antes: {len(df)}")
	df = df[df['CustomerID'].notna()]
	print(f"Filas después: {len(df)}")
	return df

def delete_negative_quantity(df):
	print(f"\n{'='*60}")
	print("ELIMINANDO FILAS CON QUANTITY NEGATIVA O CERO")
	print(f"{'='*60}")
	print(f"Filas antes: {len(df)}")
	df = df[df['Quantity'] > 0]
	print(f"Filas después: {len(df)}")
	return df
	
def delete_negative_unit(df):
	print(f"\n{'='*60}")
	print("ELIMINANDO FILAS CON UNITPRICE NEGATIVO O CERO")
	print(f"{'='*60}")
	print(f"Filas antes: {len(df)}")
	df = df[df['UnitPrice'] > 0]
	print(f"Filas después: {len(df)}")
	return df

def delete_duplicates(df):
	print(f"\n{'='*60}")
	print("ELIMINANDO DUPLICADOS EXACTOS")
	print(f"{'='*60}")
	print(f"Filas antes: {len(df)}")
	df = df[~df.duplicated()]
	print(f"Filas después: {len(df)}")
	return df
