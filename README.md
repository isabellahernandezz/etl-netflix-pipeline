🎬 ETL de Películas con PostgreSQL y Railway
🧠 Descripción del Proyecto

Este proyecto implementa un pipeline ETL (Extract, Transform, Load) desarrollado en Python, utilizando un dataset de Kaggle (tmdb_5000_movies.csv) con información de películas.

El objetivo es extraer los datos, transformarlos (limpieza y normalización) y cargarlos en una base de datos PostgreSQL alojada en Railway, totalmente automatizado dentro de un entorno Docker. 🐳
etl-movies/
│
├── data/
│   └── tmdb_5000_movies.csv     # Dataset base de Kaggle
│
├── src/
│   ├── extract.py               # Módulo de extracción
│   ├── transform.py             # Módulo de transformación
│   ├── load.py                  # Módulo de carga (PostgreSQL)
│   └── main.py                  # Pipeline principal ETL
│
├── .env                         # Variables de entorno (Railway)
├── Dockerfile                   # Imagen para contenedor
├── docker-compose.yml            # Orquestación local
├── requirements.txt              # Dependencias del proyecto
└── README.md                     # Documentación (este archivo)
🚀 Ejecución del Pipeline
python src/main.py


📤 Salida esperada:

🚀 Iniciando pipeline ETL...
✅ Dataset encontrado localmente. Saltando descarga.
🔄 Transformando datos...
📤 Cargando datos en la base de datos...
🎉 Pipeline completado con éxito

🧾 Consultas SQL de verificación (opcional)

Puedes verificar los datos cargados en Railway con:

SELECT title, popularity, vote_average
FROM movies
ORDER BY popularity DESC
LIMIT 10;

🐳 Ejecución con Docker
1️⃣ Construir la imagen
docker build -t etl-movies .

2️⃣ Ejecutar el contenedor
docker run --env-file .env etl-movies

🌸 Tecnologías utilizadas

🐍 Python 3.12

🧩 Pandas para transformación de datos

🗃️ PostgreSQL en Railway

⚙️ SQLAlchemy / psycopg2 para conexión DB

🐳 Docker y docker-compose

📊 Posibles mejoras futuras

✨ Añadir dashboard de visualización (Streamlit o Power BI)
✨ Automatizar pipeline con GitHub Actions
✨ Integrar API REST para consultar películas
💖 Autor

Desarrollado por Isabella Hernandez 
