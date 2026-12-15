import pandas as pd

DTYPES = {
    "StockCode": "category",
    "Description": "category",
    "Country": "category",
    "Quantity": "int32",
    "UnitPrice": "float32",
    "CustomerID": "float32",
}

def extract(path):
    df = pd.read_csv(path, encoding="ISO-8859-1", dtype=DTYPES,parse_dates=["InvoiceDate"],date_format="%m/%d/%Y %H:%M")
    return df
