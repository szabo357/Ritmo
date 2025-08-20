# main.py
# Punto de entrada principal de la aplicación FastAPI.

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

# --- LÍNEAS MODIFICADAS ---
# Se eliminan los puntos iniciales para usar importaciones absolutas
# en lugar de relativas.
from database import engine, Base
from routers import admin, streaming, ws

# Crea las tablas en la base de datos (si no existen)
Base.metadata.create_all(bind=engine)

# Inicializa la aplicación FastAPI
app = FastAPI(
    title="Ritmo Backend V2",
    description="Backend para un reproductor de MP3 con streaming.",
    version="2.0.0",
)

# Monta un directorio para servir archivos estáticos (CSS, JS, etc.)
# Esto no es para las canciones, sino para los assets del panel de admin.
app.mount("/static", StaticFiles(directory="static"), name="static")

# Incluye los routers de las diferentes secciones de la aplicación
app.include_router(admin.router, prefix="/admin", tags=["Admin"])
app.include_router(streaming.router, tags=["Streaming"])
app.include_router(ws.router, tags=["WebSockets"])

@app.get("/", tags=["Root"])
async def read_root():
    """
    Endpoint raíz para verificar que la API está funcionando.
    """
    return {"message": "Bienvenido al backend de Ritmo V2"}