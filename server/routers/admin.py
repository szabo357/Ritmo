# Endpoints relacionados con el panel de administración.

from fastapi import APIRouter, Depends, Request, UploadFile, File, HTTPException
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
import shutil
import uuid
from pathlib import Path

# Importaciones locales
import crud 
import schemas
from database import SessionLocal
from ws_manager import manager

# Configuración del router y plantillas
router = APIRouter()
templates = Jinja2Templates(directory="templates")

# Directorio para almacenar las canciones subidas
STORAGE_PATH = Path("storage/songs")
STORAGE_PATH.mkdir(parents=True, exist_ok=True) # Asegura que el directorio exista

# --- Dependencia para la sesión de la base de datos ---
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Endpoints ---

@router.get("/upload", response_class=HTMLResponse)
async def get_upload_form(request: Request):
    """Muestra el formulario para subir canciones."""
    return templates.TemplateResponse("upload.html", {"request": request})

@router.post("/upload")
async def upload_song(file: UploadFile = File(...), db: Session = Depends(get_db)):
    """Procesa el archivo de canción subido."""
    # 1. Validación del archivo
    if file.content_type != "audio/mpeg":
        raise HTTPException(status_code=400, detail="Formato de archivo no válido. Solo se aceptan MP3.")

    # 2. Generar nombre de archivo único
    file_extension = Path(file.filename).suffix
    unique_filename = f"{uuid.uuid4()}{file_extension}"
    file_path = STORAGE_PATH / unique_filename

    # 3. Guardar el archivo físico
    try:
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
    finally:
        file.file.close()

    # 4. Extraer metadatos (usando mutagen - se instalará más tarde)
    # Por ahora, usaremos valores por defecto.
    # TODO: Implementar extracción real de metadatos con mutagen
    song_metadata = {
        "title": Path(file.filename).stem,
        "artist": "Desconocido",
        "duration": 0.0, # Se necesita una librería para calcular esto
    }

    # 5. Guardar en la base de datos
    song_to_create = schemas.SongCreate(
        **song_metadata,
        file_path=str(file_path)
    )
    crud.create_song(db=db, song=song_to_create)

    # 6. Redirigir al dashboard
    return RedirectResponse(url="/admin/dashboard", status_code=303)


@router.get("/dashboard", response_class=HTMLResponse)
async def get_dashboard(request: Request, db: Session = Depends(get_db)):
    """Muestra el dashboard con métricas."""
    # 1. Obtener Top 10 Canciones
    top_songs = crud.get_top_songs(db=db, limit=10)

    # 2. Obtener Usuarios Activos
    active_users = manager.get_active_connections_count()

    # 3. Renderizar la plantilla
    return templates.TemplateResponse("dashboard.html", {
        "request": request,
        "songs": top_songs,
        "active_users": active_users
    })