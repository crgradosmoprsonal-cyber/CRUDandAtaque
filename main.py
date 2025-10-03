from fastapi import FastAPI
from sqlmodel import SQLModel, Field
from typing import Optional

app = FastAPI(title="Examen")

class Usuario(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(sa_column_kwargs={"unique":True})
    password: str
    email: Optional[str] = None
    is_active: Optional[bool] = None

Usuarios = [
    {"id": 1, "username": "Crisxd3", "password": "aoo"},
    {"id": 2, "username": "Kattyxd2", "password": "ooe"},
    {"id": 3, "username": "Kataxd1", "password": "xd"}
]

@app.post("/usuarios/")
def ingresarUsuario(nuevo: Usuario):
    nuevo_id = len(Usuarios) + 1
    usuario_dict = nuevo.dict()
    usuario_dict["id"] = nuevo_id
    Usuarios.append(usuario_dict)
    return {"mensaje": "Usuario creado", "usuario": usuario_dict}

@app.get("/usuarios/")
def imprimirusuarios():
    return Usuarios 

@app.get("/usuarios/{id}")
def imprimirUsuario(id: int):
    for U in Usuarios:
        if U["id"] == id:
            return U["username"]
    return {"error": "Usuario no encontrado"}

@app.put("/usuarios/{id}")
def actualizarUsuario(id: int, actualizar: Usuario):
    for U in Usuarios:
        if U["id"] == id:
            U["username"] = actualizar.username
            U["email"] = actualizar.email
            U["is_active"] = actualizar.is_active
            return {"mensaje": "Usuario actualizado correctamente", "usuario": U}
    return {"mensaje": "Usuario no encontrado"}

@app.delete("/usuarios/{id}")
def borrarUsuario(id: int):
    for U in Usuarios:
        if U["id"] == id:
            Usuarios.remove(U)
            return {"mensaje": f"Usuario con id {id} eliminado"}
    return {"error": "Usuario no encontrado"}

@app.post("/login")
def loginUsuario(username: str, password: str):
    for U in Usuarios:
        if U["username"] == username:
            if U["password"] == password:
                return {"mensaje": "Has ingresado correctamente"}
            return {"error": "clave incorrecta"}
    return {"error": "Usuario no encontrado"}    