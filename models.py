from typing import Optional, List
from sqlmodel import Field, SQLModel, Relationship

# 1. Modelos Base

class VehiculoBase(SQLModel):
    placa: str = Field(primary_key=True, index=True, unique=True, description="Placa única del vehículo, usada como clave primaria.")
    marca: str
    modelo: str
    # CAMBIO: Ahora es Capacidad_Pasajeros
    capacidad_pasajeros: int = Field(gt=0, description="Capacidad máxima de pasajeros.")
    nombre_operario: str

class DestinoBase(SQLModel):
    nombre_ciudad_o_municipio: str = Field(index=True, unique=True, description="Nombre de la ciudad o municipio de destino.")
    cant_peajes: int = Field(ge=0, description="Cantidad de peajes en la ruta desde Bogotá.")
    estado_via: str = Field(description="Estado general de la vía (ej: 'Bueno', 'Regular', 'Malo').")

class RutaBase(SQLModel):
    # Partida es fija en "Bogotá"
    partida: str = Field(default="Bogotá", description="Punto de partida (fijo en Bogotá).", const=True)
    hora_salida: str
    tiem_aprox_viaje: str = Field(description="Tiempo aproximado de viaje (ej: '10 horas').")
    
    # Claves de relación (Foreign Keys)
    placa_vehiculo: Optional[str] = Field(default=None, foreign_key="vehiculo.placa")
    id_destino: Optional[int] = Field(default=None, foreign_key="destino.id_destino")

# 2. Modelos de Tabla (con Claves y Relaciones)

class Vehiculo(VehiculoBase, table=True):
    # La placa ya es la clave primaria.
    rutas: List["Ruta"] = Relationship(back_populates="vehiculo")

class Destino(DestinoBase, table=True):
    id_destino: Optional[int] = Field(default=None, primary_key=True, description="ID autogenerado del destino.")
    rutas: List["Ruta"] = Relationship(back_populates="destino")

class Ruta(RutaBase, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    
    # Relaciones de vuelta (N:1) - Referencia a los objetos
    vehiculo: Vehiculo = Relationship(back_populates="rutas")
    destino: Destino = Relationship(back_populates="rutas")

# 3. Modelos de Esquema (Pydantic/API)

class VehiculoCrear(VehiculoBase):
    pass
class DestinoCrear(DestinoBase):
    pass
class RutaCrear(RutaBase):
    partida: Optional[str] = None 
    
class VehiculoLeer(VehiculoBase):
    pass 
class DestinoLeer(DestinoBase):
    id_destino: int
class RutaLeer(RutaBase):
    id: int

class RutaLeerDetalle(RutaLeer):
    vehiculo: VehiculoLeer
    destino: DestinoLeer