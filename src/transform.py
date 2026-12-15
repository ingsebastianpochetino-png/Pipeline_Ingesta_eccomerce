import pandas as pd

def transform(df):
    # 1. Nulos
    df = df.dropna(subset=["Description"]).copy()
    df["CustomerID"] = df["CustomerID"].fillna(0).astype("int32")

    # 2. Duplicados: consolidar sumando Quantity
    columnas = ["InvoiceNo", "StockCode", "Description", "InvoiceDate",
                "UnitPrice", "CustomerID", "Country"]
    df = df.groupby(columnas, observed=True, as_index=False)["Quantity"].sum()

    # 3. Normalizar nombres de columnas
    df = df.rename(columns={
        "InvoiceNo": "invoice_no",
        "StockCode": "stock_code",
        "Description": "description",
        "Quantity": "quantity",
        "InvoiceDate": "invoice_date",
        "UnitPrice": "unit_price",
        "CustomerID": "customer_id",
        "Country": "country",
    })

    return df
