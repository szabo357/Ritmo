# Contiene las funciones para interactuar con la base de datos (Create, Read, Update, Delete).
# Esto mantiene la lógica de la base de datos separada de la lógica de los endpoints.

from sqlalchemy.orm import Session
import models 
import schemas

def get_song(db: Session, song_id: int):
    """
    Obtiene una canción por su ID.
    """
    return db.query(models.Song).filter(models.Song.id == song_id).first()

def create_song(db: Session, song: schemas.SongCreate):
    """
    Crea un nuevo registro de canción en la base de datos.
    """
    db_song = models.Song(
        title=song.title,
        artist=song.artist,
        duration=song.duration,
        file_path=song.file_path
    )
    db.add(db_song)
    db.commit()
    db.refresh(db_song)
    return db_song

def get_top_songs(db: Session, limit: int = 10):
    """
    Obtiene las canciones más reproducidas.
    """
    return db.query(models.Song).order_by(models.Song.play_count.desc()).limit(limit).all()

def increment_play_count(db: Session, song_id: int):
    """
    Incrementa el contador de reproducciones de una canción.
    """
    db_song = get_song(db, song_id)
    if db_song:
        db_song.play_count += 1
        db.commit()
        db.refresh(db_song)
    return db_song

def create_user_activity(db: Session, song_id: int, user_id: str):
    """
    Registra la actividad de reproducción de un usuario.
    """
    db_activity = models.UserActivity(song_id=song_id, user_id=user_id)
    db.add(db_activity)
    db.commit()
    db.refresh(db_activity)
    return db_activity