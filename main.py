from fastapi import FastAPI, HTTPException 
from typing import List, Optional
from uuid import UUID, uuid4
from model import Genero, Role, Usuario

app = FastAPI()

db: List[Usuario] = [
    Usuario(
        id=uuid4(),
        primerNombre="Edwin",
        apellidos="Cabrera Rosales",
        genero=Genero.masculino,
        # CORRECCIÓN 2: Usa 'Role.user' (singular)
        roles=[Role.user]
    ),
    Usuario(
        id=uuid4(),
        primerNombre="Edwin",
        apellidos="Cabrera Rosales",
        genero=Genero.masculino,
        roles=[Role.user]
    ),
    Usuario(
        id=uuid4(),
        primerNombre="Edwin",
        apellidos="Cabrera Rosales",
        genero=Genero.masculino,
        roles=[Role.user]
    )
]

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/api/v1/users")
async def get_users():
    return db


@app.get("/api/v1/users/{user_id}")
async def get_user(user_id: UUID):
    for user in db:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="Usuario no encontrado")


@app.put("/api/v1/users/{user_id}")
async def update_user(user_id: UUID, user_update: Usuario):
    for user in db:
        if user.id == user_id:
            user.primerNombre = user_update.primerNombre
            user.apellidos = user_update.apellidos
            user.genero = user_update.genero
            user.roles = user_update.roles
            return user
    raise HTTPException(status_code=404, detail="Usuario no encontrado")


@app.delete("/api/v1/users/{user_id}")
async def delete_user(user_id: UUID):
    for user in db:
        if user.id == user_id:
            db.remove(user)
            return {"message": "Usuario eliminado exitosamente"}
    raise HTTPException(status_code=404, detail="Usuario no encontrado")