# Definición de los modelos de datos Pydantic (schemas).
# Estos se usan para la validación, serialización y documentación de la API.

from pydantic import BaseModel
from typing import Optional

class SongBase(BaseModel):
    """Schema base para una canción, con campos comunes."""
    title: Optional[str] = "Sin Título"
    artist: Optional[str] = "Artista Desconocido"
    duration: Optional[float] = 0.0

class SongCreate(SongBase):
    """Schema para crear una nueva canción. Requiere la ruta del archivo."""
    file_path: str

class Song(SongBase):
    """
    Schema para leer datos de una canción desde la API.
    Incluye el ID y el contador de reproducciones.
    """
    id: int
    play_count: int

    class Config:
        """
        Configuración para Pydantic.
        orm_mode = True le dice a Pydantic que lea los datos
        incluso si no es un diccionario, sino un modelo ORM.
        """
        from_attributes = True

