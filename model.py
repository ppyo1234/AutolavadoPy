"""
Módulo de modelos de datos.
Define las estructuras de usuario y enumeraciones para la API.
"""
from enum import Enum
from pydantic import BaseModel

class Genero(str, Enum):
    """Enumeración para los tipos de género."""
    MASCULINO = "masculino"
    FEMENINO = "femenino"
    OTRO = "otro"

class Rol(str, Enum):
    """Enumeración para los roles de usuario."""
    ADMIN = "admin"
    USER = "user"

class User(BaseModel):
    """
    Modelo de Usuario.
    Define los campos requeridos para registrar y leer usuarios.
    """
    # pylint: disable=too-few-public-methods
    id: str | None = None
    first_name: str
    last_name: str
    gender: Genero
    roles: list[Rol]

