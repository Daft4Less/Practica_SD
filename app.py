from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Tarea(BaseModel):
    titulo: str
    descripcion: str

tareas = {}

contador_id = 1

@app.get("/tareas")
def obtener_tareas():
    return tareas

@app.get("/tareas/{id}")
def obtener_tarea(id: int):

    if id not in tareas:
        raise HTTPException(
            status_code=404,
            detail="La tarea no existe"
        )

    return tareas[id]

@app.post("/tareas")
def crear_tarea(tarea: Tarea):

    global contador_id

    tareas[contador_id] = {
        "id": contador_id,
        "titulo": tarea.titulo,
        "descripcion": tarea.descripcion,
        "estado": "pendiente"
    }

    contador_id += 1

    return {
        "mensaje": "Tarea creada correctamente"
    }

@app.put("/tareas/{id}")
def completar_tarea(id: int):

    if id not in tareas:
        raise HTTPException(
            status_code=404,
            detail="La tarea no existe"
        )

    tareas[id]["estado"] = "completada"

    return {
        "mensaje": "Tarea completada"
    }

@app.delete("/tareas/{id}")
def eliminar_tarea(id: int):

    if id not in tareas:
        raise HTTPException(
            status_code=404,
            detail="La tarea no existe"
        )

    del tareas[id]

    return {
        "mensaje": "Tarea eliminada"
    }