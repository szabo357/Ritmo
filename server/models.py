# Definición de los modelos de la base de datos (tablas) usando SQLAlchemy ORM.

from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from database import Base

class Song(Base):
    """
    Modelo para la tabla 'songs'.
    Almacena información sobre cada canción en el catálogo.
    """
    __tablename__ = "songs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, default="Sin Título")
    artist = Column(String, index=True, default="Artista Desconocido")
    duration = Column(Float, default=0.0)
    file_path = Column(String, unique=True, nullable=False)
    play_count = Column(Integer, default=0)

    # Relación con la tabla de actividad de usuario
    activities = relationship("UserActivity", back_populates="song")

class UserActivity(Base):
    """
    Modelo para la tabla 'user_activity'.
    Registra cada vez que un usuario reproduce una canción.
    """
    __tablename__ = "user_activity"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True) # Se asume un ID de usuario simple (ej. string)
    song_id = Column(Integer, ForeignKey("songs.id"))
    timestamp = Column(DateTime(timezone=True), server_default=func.now())

    # Relación con la tabla de canciones
    song = relationship("Song", back_populates="activities")