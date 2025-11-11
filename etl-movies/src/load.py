import os
from sqlalchemy import create_engine
from dotenv import load_dotenv

load_dotenv()

def load_data(df):
    """Carga los datos transformados a PostgreSQL"""
    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST")
    port = os.getenv("DB_PORT")
    db = os.getenv("DB_NAME")

    engine = create_engine(f'postgresql://{user}:{password}@{host}:{port}/{db}')
    df.to_sql('movies', engine, if_exists='replace', index=False)
    print("✅ Datos cargados correctamente en Railway PostgreSQL")
