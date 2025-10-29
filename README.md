# TRANSPORTES_SIGMOTOA-PRE-PARCIAL-DESARROLLO_SOFTWARE-
API REST para la empresa 'TRANSPORTES SIGMOTOA' para la organización de la información y otras áreas de negocio. Catálogo de 'Rutas' respecto de cada bus. 

AUTOR: Jhon Alexander Rodriguez Redondo  
ASIGNATURA: Desarrollo de Software 

# API REST: Catálogo de Rutas de Transporte

Este proyecto implementa un API REST para la gestión de Vehículos, Destinos y su asignación de Rutas, utilizando **FastAPI** y **SQLModel** con **SQLite** como motor de persistencia.

## Requerimientos Técnicos

* Python 3.9+
* `pip install fastapi uvicorn sqlmodel`

## Uso

1.  Clonar el repositorio.
2.  Asegurarse de que el archivo principal se llame `main.py`.
3.  Ejecutar el API:
    ```bash
    uvicorn main:app --reload
    ```
4.  El servicio estará disponible en `http://localhost:8000`.

## Endpoints Clave

| Entidad | Acción | Método | Ruta |
| :--- | :--- | :--- | :--- |
| **Destino** | Crear | `POST` | `/destinos/` |
| **Vehículo** | Crear | `POST` | `/vehiculos/` |
| **Ruta** | Crear | `POST` | `/rutas/` |
| **Ruta** | Leer Todos | `GET` | `/rutas/` |

**Documentación Interactiva:** `http://localhost:8000/docs`

## Diseño y Modelado

El sistema se basa en una relación **N:M** (Muchos Vehículos a Muchos Destinos) implementada a través de la tabla intermedia **Ruta**, que contiene las claves foráneas a `vehiculo` y `destino`. El punto de partida de todas las rutas se asume fijo en **Bogotá**.