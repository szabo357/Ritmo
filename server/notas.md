Sistema de Streaming de Canciones MP3.
Backend construido con FastApi, SQLAlquemy y mysql-connector-python.
Estructura del Proyecto

/server/
├── storage/      
│   └── songs/    <-- Esta subcarpeta guardara las canciones subidas al servidor.
├── static/       <-- Esta carpeta guardara archivos css y js.
├── templates/
│   └── dashboard.html
│   └── upload.html
├── routers/
│   └── admin.py
│   └── streaming.py
│   └── ws.py
├── crud.py
├── database.py
├── main.py
├── models.py
├── schemas.py
├── ws_manager.py
└── ... (otros archivos)

Pasos a seguir:
1. crear el entorno virtual y activarlo
   python -m venv .venv
   .\.venv\Scripts\activate

2. Asegurarse que pip esté actualizado ingresar en consola:
   python.exe -m pip install --upgrade pip

3. Instalar las librerías de FastAPI y SQLAlquemy y mysql-connector-python
   pip install "fastapi[standard]" SQLAlchemy mysql-connector-python mutagen

4. Crear la estructura del proyecto.
5. correr el servidor: uvicorn main:app --reload
6. 


Librería para manejar los metadatos de archivos de audio: https://pypi.org/project/mutagen/