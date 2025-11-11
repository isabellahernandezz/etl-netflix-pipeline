from extract import extract_data
from transform import transform_data
from load import load_data

if __name__ == "__main__":
    print("🚀 Iniciando pipeline ETL...")
    extract_data()
    df = transform_data()
    load_data(df)
    print("🎉 Pipeline completado con éxito")
