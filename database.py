from sqlmodel import create_engine, SQLModel, Session
from typing import Generator
# Importamos los modelos
from models import Vehiculo, Destino, Ruta 

# Configuración de la Base de Datos SQLite
sqlite_file_name = "transporte.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"

engine = create_engine(sqlite_url, echo=True)

def crear_bd_y_tablas():
    """Crea las tablas en la DB si no existen."""
    SQLModel.metadata.create_all(engine)

# Función de dependencia (Dependency Injection) para FastAPI
def obtener_sesion() -> Generator[Session, None, None]:
    """Provee una sesión de base de datos a los endpoints."""
    with Session(engine) as session:
        yield session