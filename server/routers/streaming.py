# routers/streaming.py
# Endpoints para el streaming y descarga de canciones.

from fastapi import APIRouter, Depends, HTTPException, Request, status
from fastapi.responses import StreamingResponse, FileResponse
from sqlalchemy.orm import Session
from pathlib import Path
import os

import crud
from database import SessionLocal

router = APIRouter()

# --- Dependencia para la sesión de la base de datos ---
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- Lógica de Streaming con soporte para Range Headers ---
def send_bytes_range_requests(file_path: Path, start: int, end: int, chunk_size: int = 10_000):
    """
    Generador para enviar partes de un archivo (chunks) basado en un rango de bytes.
    """
    with file_path.open('rb') as f:
        f.seek(start)
        while (pos := f.tell()) <= end:
            read_size = min(chunk_size, end - pos + 1)
            yield f.read(read_size)

@router.get("/stream/{song_id}")
async def stream_song(song_id: int, request: Request, db: Session = Depends(get_db)):
    """Endpoint de streaming que soporta 'seeking' a través de Range headers."""
    db_song = crud.get_song(db, song_id=song_id)
    if not db_song:
        raise HTTPException(status_code=404, detail="Canción no encontrada")

    file_path = Path(db_song.file_path)
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Archivo de canción no encontrado en el servidor")

    # Incrementar métricas
    crud.increment_play_count(db, song_id=song_id)
    # Asumimos un user_id genérico por ahora. En una app real, vendría del token.
    crud.create_user_activity(db, song_id=song_id, user_id="user_test")

    file_size = os.stat(file_path).st_size
    range_header = request.headers.get('range')
    headers = {
        'Content-Type': 'audio/mpeg',
        'Accept-Ranges': 'bytes',
        'Content-Length': str(file_size),
        'Access-Control-Expose-Headers': 'Content-Range, Accept-Ranges, Content-Length, Content-Type',
    }

    if range_header:
        range_value = range_header.strip().split('=')[1]
        start_str, end_str = range_value.split('-')
        start = int(start_str)
        end = int(end_str) if end_str else file_size - 1
        
        if start >= file_size or end >= file_size:
            raise HTTPException(status_code=status.HTTP_416_REQUESTED_RANGE_NOT_SATISFIABLE)

        headers['Content-Length'] = str(end - start + 1)
        headers['Content-Range'] = f'bytes {start}-{end}/{file_size}'
        
        return StreamingResponse(
            send_bytes_range_requests(file_path, start, end),
            status_code=status.HTTP_206_PARTIAL_CONTENT,
            headers=headers
        )

    return StreamingResponse(
        (chunk for chunk in file_path.open('rb')),
        status_code=status.HTTP_200_OK,
        headers=headers
    )


@router.get("/download/{song_id}")
async def download_song(song_id: int, db: Session = Depends(get_db)):
    """Endpoint para descargar una canción completa."""
    db_song = crud.get_song(db, song_id=song_id)
    if not db_song:
        raise HTTPException(status_code=404, detail="Canción no encontrada")

    file_path = Path(db_song.file_path)
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Archivo de canción no encontrado en el servidor")

    # Usamos el título y artista para el nombre del archivo descargado
    filename = f"{db_song.artist} - {db_song.title}.mp3"

    return FileResponse(path=file_path, media_type='audio/mpeg', filename=filename)