🎥 ETL Movies — Pipeline con PostgreSQL y Docker
🌸 Proyecto desarrollado en Codespaces y desplegado con Railway

Este proyecto implementa un pipeline ETL (Extract, Transform, Load) utilizando Python, PostgreSQL, y Docker, para procesar el dataset de películas TMDB 5000 Movies.
El objetivo es extraer los datos, transformarlos y cargarlos automáticamente a una base de datos en la nube.

🚀 Características principales

🧩 Extracción automática del dataset tmdb_5000_movies.csv

🧠 Transformación de datos: limpieza, normalización y selección de columnas clave

🗄️ Carga en una base de datos PostgreSQL alojada en Railway

🐳 Ejecución automatizada mediante Docker Compose

🔒 Variables de entorno seguras (.env)

📂 Estructura del proyecto
etl-movies/
│
├── data/
│   └── tmdb_5000_movies.csv              # Dataset local
│
├── src/
│   ├── extract.py                        # Módulo de extracción
│   ├── transform.py                      # Módulo de transformación
│   ├── load.py                           # Módulo de carga (a PostgreSQL)
│   └── main.py                           # Script principal del pipeline
│
├── .env                                  # Variables de entorno (Railway)
├── Dockerfile                            # Imagen Docker
├── docker-compose.yml                    # Configuración de servicios
├── requirements.txt                      # Dependencias del proyecto
├── test_connection.py                    # Script para probar conexión
└── README.md                             # Este archivo ✨

⚙️ Instalación y configuración
1️⃣ Clonar el repositorio
git clone https://github.com/tuusuario/etl-movies.git
cd etl-movies

2️⃣ Crear el entorno virtual
python -m venv venv
source venv/bin/activate  # En macOS/Linux
venv\Scripts\activate     # En Windows

3️⃣ Instalar dependencias
pip install -r requirements.txt

🔑 Configurar variables de entorno (.env)

Crea un archivo .env en la raíz del proyecto con tus credenciales de Railway 👇


🧪 Probar la conexión

Ejecuta:

python test_connection.py


✅ Si ves el mensaje
Conexión exitosa a Railway Postgres!
tu base de datos está lista 🎉

🔄 Ejecutar el pipeline completo
python src/main.py


Verás algo como:

🚀 Iniciando pipeline ETL...
✅ Dataset encontrado localmente. Saltando descarga.
🔄 Transformando datos...
📤 Cargando datos en la base de datos...
🎉 Pipeline completado con éxito

🐳 Ejecución con Docker

También puedes ejecutar todo con Docker Compose:

docker-compose up --build

🧠 Qué hace cada parte del ETL
Etapa	Archivo	Descripción
🧩 Extract	extract.py	Verifica y carga el archivo CSV desde la carpeta data/
🧹 Transform	transform.py	Limpia los datos, normaliza columnas y selecciona las más relevantes
📦 Load	load.py	Carga el DataFrame transformado a la base de datos PostgreSQL
🚀 Main	main.py	Orquesta el flujo completo del ETL
📊 Visualización en Railway

Abre tu proyecto en Railway

Entra a tu base de datos PostgreSQL

Usa el SQL Editor para ejecutar consultas:

SELECT * FROM movies LIMIT 10;


Deberías ver los datos del dataset cargados exitosamente 🎬

🌸 Ramas del proyecto
Rama	Descripción
main	Versión estable del proyecto
dev-etl	Desarrollo del pipeline ETL
docs-mejoras	Documentación, README y mejoras visuales
✨ Autor

👩‍💻 Isabella Hernández
