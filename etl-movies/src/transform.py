import pandas as pd

def transform_data():
    """Limpia y transforma los datos"""
    df = pd.read_csv('data/tmdb_5000_movies.csv')
    df = df[['title', 'budget', 'revenue', 'runtime', 'vote_average', 'release_date']]
    df.dropna(inplace=True)
    df['profit'] = df['revenue'] - df['budget']
    df['release_year'] = pd.to_datetime(df['release_date']).dt.year
    print("✅ Datos transformados correctamente")
    return df
