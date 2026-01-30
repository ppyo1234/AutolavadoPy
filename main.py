"""
Módulo principal de la API.
Gestiona las operaciones CRUD para los usuarios del sistema de autolavado.
"""
from typing import List
from uuid import UUID, uuid4
from fastapi import FastAPI, HTTPException
from model import Genero, Rol, User

app = FastAPI()

# Base de datos simulada
# Nota: Usamos los nombres en inglés (first_name, etc.) para coincidir con model.py
db: List[User] = [
    User(
        id=str(uuid4()),
        first_name="Edwin",
        last_name="Cabrera Rosales",
        gender=Genero.MASCULINO,
        roles=[Rol.USER]
    ),
    User(
        id=str(uuid4()),
        first_name="Edwin",
        last_name="Cabrera Rosales",
        gender=Genero.MASCULINO,
        roles=[Rol.USER]
    ),
    User(
        id=str(uuid4()),
        first_name="Edwin",
        last_name="Cabrera Rosales",
        gender=Genero.MASCULINO,
        roles=[Rol.USER]
    )
]

@app.get("/")
async def root():
    """Ruta de bienvenida."""
    return {"message": "Hello World"}

@app.get("/api/v1/users")
async def get_users():
    """Obtiene la lista de todos los usuarios."""
    return db

@app.get("/api/v1/users/{user_id}")
async def get_user(user_id: UUID):
    """Obtiene un usuario específico por su ID."""
    for user in db:
        if user.id == str(user_id):
            return user
    raise HTTPException(status_code=404, detail="Usuario no encontrado")

@app.put("/api/v1/users/{user_id}")
async def update_user(user_id: UUID, user_update: User):
    """Actualiza la información de un usuario existente."""
    for user in db:
        if user.id == str(user_id):
            user.first_name = user_update.first_name
            user.last_name = user_update.last_name
            user.gender = user_update.gender
            user.roles = user_update.roles
            return user
    raise HTTPException(status_code=404, detail="Usuario no encontrado")

@app.delete("/api/v1/users/{user_id}")
async def delete_user(user_id: UUID):
    """Elimina un usuario de la base de datos."""
    # Iteramos sobre una COPIA de la lista (db[:]) para evitar errores al borrar
    for user in db[:]:
        if user.id == str(user_id):
            db.remove(user)
            return {"message": "Usuario eliminado exitosamente"}
    raise HTTPException(status_code=404, detail="Usuario no encontrado")

    