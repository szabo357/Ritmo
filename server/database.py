# Configuración de la conexión a la base de datos con SQLAlchemy.

from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# URL de conexión para una base de datos SQLite.
# SQLite es una base de datos basada en un solo archivo, ideal para desarrollo.
SQLALCHEMY_DATABASE_URL = "sqlite:///./ritmo.db"

# Crea el motor de SQLAlchemy.
# El argumento `connect_args` es necesario solo para SQLite para permitir
# que múltiples hilos interactúen con la base de datos.
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# Crea una fábrica de sesiones (SessionLocal) que se usará para crear
# nuevas sesiones de base de datos para cada petición.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base es una clase base para nuestros modelos de SQLAlchemy.
# Heredaremos de esta clase para crear nuestras tablas/modelos ORM.
Base = declarative_base()

