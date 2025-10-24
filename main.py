from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

# Crear instancia de FastAPI
app = FastAPI(title="Items API", description="API para manejar items con nombre, precio e ID", version="1.0.0")

# Modelo de datos para Item
class Item(BaseModel):
    id: Optional[int] = None
    nombre: str
    precio: float

# Base de datos en memoria (para este ejemplo)
items_db = [
    {"id": 1, "nombre": "Laptop Dell", "precio": 899.99},
    {"id": 2, "nombre": "Mouse Logitech", "precio": 25.50},
    {"id": 3, "nombre": "Teclado Mecánico", "precio": 75.00}
]
next_id = 4

@app.get("/")
async def root():
    return {"message": "Bienvenido a la API de Items"}

@app.get("/items", response_model=List[Item])
async def get_items():
    """Obtener todos los items"""
    return items_db

@app.get("/items/{item_id}", response_model=Item)
async def get_item(item_id: int):
    """Obtener un item específico por ID"""
    for item in items_db:
        if item.id == item_id:
            return item
    raise HTTPException(status_code=404, detail="Item no encontrado")

@app.post("/items", response_model=Item)
async def create_item(item: Item):
    """Crear un nuevo item"""
    global next_id
    item.id = next_id
    next_id += 1
    items_db.append(item)
    return item

@app.put("/items/{item_id}", response_model=Item)
async def update_item(item_id: int, item: Item):
    """Actualizar un item existente"""
    for i, existing_item in enumerate(items_db):
        if existing_item.id == item_id:
            item.id = item_id
            items_db[i] = item
            return item
    raise HTTPException(status_code=404, detail="Item no encontrado")

@app.delete("/items/{item_id}")
async def delete_item(item_id: int):
    """Eliminar un item"""
    for i, item in enumerate(items_db):
        if item.id == item_id:
            deleted_item = items_db.pop(i)
            return {"message": f"Item '{deleted_item.nombre}' eliminado exitosamente"}
    raise HTTPException(status_code=404, detail="Item no encontrado")

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
