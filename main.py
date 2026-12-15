from src.extract import extract
from src.transform import transform
from src.load import load

def main():
    df = extract("data/raw/data.csv")
    df = transform(df)
    load(df, "data/processed/data.parquet")
    print("Pipeline ejecutado correctamente")

if __name__ == "__main__":
    main()
