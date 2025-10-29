from typing import List
from contextlib import asynccontextmanager

from fastapi import FastAPI, Depends, HTTPException, status
from sqlmodel import Session, select

# Importamos las configuraciones y los modelos
from database import crear_bd_y_tablas, obtener_sesion
from models import (
    Vehiculo, VehiculoCrear, VehiculoLeer,
    Destino, DestinoCrear, DestinoLeer,
    Ruta, RutaCrear, RutaLeer, RutaLeerDetalle
)

# Configuración del Ciclo de Vida de la Aplicación

@asynccontextmanager
async def ciclo_vida(app: FastAPI):
    print("Iniciando la aplicación y creando tablas en la DB...")
    crear_bd_y_tablas()
    yield
    print("Cerrando la aplicación...")

# Inicialización de FastAPI
app = FastAPI(
    title="API TRANSPORTES SIGMOTOA - CATÁLOGO DE RUTAS",
    description="ORGANIZACIÓN DE TRANSPORTES SIGMOTOA - Gestión de rutas, vehículos y destinos.",
    version="1.1.0",
    lifespan=ciclo_vida,
)

# Endpoints para RUTAS

@app.post("/rutas/", response_model=RutaLeer, status_code=status.HTTP_201_CREATED, tags=["1. Rutas"])
def crear_ruta(ruta_data: RutaCrear, session: Session = Depends(obtener_sesion)):
    """
    CREACIÓN DE ASIGNACIÓN DE RUTA. 
    NOTA: LA PLACA Y EL DESTINO DEBEN EXISTIR PREVIAMENTE.
    """
    # 1. Validación de Placa y Destino (Manejo de Error HTTP 404)
    vehiculo = session.get(Vehiculo, ruta_data.placa_vehiculo)
    destino = session.get(Destino, ruta_data.id_destino)
    
    if not vehiculo:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"VEHÍCULO CON PLACA '{ruta_data.placa_vehiculo}' NO ENCONTRADO."
        )
    if not destino:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"DESTINO CON ID '{ruta_data.id_destino}' NO ENCONTRADO."
        )

    # 2. Persistencia
    db_ruta = Ruta.model_validate(ruta_data)
    # Establecer la partida fija por regla de negocio
    db_ruta.partida = "Bogotá" 
    
    session.add(db_ruta)
    session.commit()
    session.refresh(db_ruta)
    return db_ruta

@app.get("/rutas/", response_model=List[RutaLeerDetalle], tags=["1. Rutas"])
def leer_rutas(offset: int = 0, limit: int = 100, session: Session = Depends(obtener_sesion)):
    """Obtiene la lista completa de todas las Rutas con detalles de Vehículo y Destino."""
    rutas = session.exec(
        select(Ruta).offset(offset).limit(limit)
    ).all()
    return rutas

@app.get("/rutas/{ruta_id}", response_model=RutaLeerDetalle, tags=["1. Rutas"])
def leer_ruta(ruta_id: int, session: Session = Depends(obtener_sesion)):
    """Obtiene una Ruta específica por su ID."""
    ruta = session.get(Ruta, ruta_id)
    if not ruta:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Ruta no encontrada")
    return ruta

# Endpoints para VEHÍCULOS (Buses)

@app.post("/vehiculos/", response_model=VehiculoLeer, status_code=status.HTTP_201_CREATED, tags=["2. Vehículos"])
def crear_vehiculo(vehiculo_data: VehiculoCrear, session: Session = Depends(obtener_sesion)):
    """Registra un nuevo Vehículo (Bus)."""
    db_vehiculo = Vehiculo.model_validate(vehiculo_data)
    session.add(db_vehiculo)
    try:
        session.commit()
        session.refresh(db_vehiculo)
        return db_vehiculo
    except Exception:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="La placa ya existe o hay un dato inválido. Verifique la placa."
        )

@app.get("/vehiculos/", response_model=List[VehiculoLeer], tags=["2. Vehículos"])
def leer_vehiculos(session: Session = Depends(obtener_sesion)):
    """Obtiene la lista de todos los Vehículos."""
    vehiculos = session.exec(select(Vehiculo)).all()
    return vehiculos

# Endpoints para DESTINOS

@app.post("/destinos/", response_model=DestinoLeer, status_code=status.HTTP_201_CREATED, tags=["3. Destinos"])
def crear_destino(destino_data: DestinoCrear, session: Session = Depends(obtener_sesion)):
    """Registra un nuevo Destino (Ciudad/Municipio)."""
    db_destino = Destino.model_validate(destino_data)
    session.add(db_destino)
    try:
        session.commit()
        session.refresh(db_destino)
        return db_destino
    except Exception:
        session.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail="El nombre del destino ya existe o hay un dato inválido."
        )

@app.get("/destinos/", response_model=List[DestinoLeer], tags=["3. Destinos"])
def leer_destinos(session: Session = Depends(obtener_sesion)):
    """Obtiene la lista de todos los Destinos."""
    destinos = session.exec(select(Destino)).all()
    return destinos