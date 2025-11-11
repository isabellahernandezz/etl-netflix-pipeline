import os

def extract_data():
    """Verifica que el dataset esté en la carpeta data/"""
    file_path = 'data/tmdb_5000_movies.csv'
    if os.path.exists(file_path):
        print("✅ Dataset encontrado localmente. Saltando descarga.")
    else:
        raise FileNotFoundError(
            "❌ No se encontró el archivo tmdb_5000_movies.csv en la carpeta data/. "
            "Por favor súbelo manualmente desde Kaggle."
        )
