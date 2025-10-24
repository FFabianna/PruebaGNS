# Items API con FastAPI

Una API REST simple para manejar items con nombre, precio e ID, construida con FastAPI y Docker.

## Características

- Endpoints GET y POST para items
- Modelo de datos con nombre, precio e ID
- Documentación automática con Swagger UI
- Containerización con Docker
- Validación de datos con Pydantic

## Endpoints Disponibles

- `GET /` - Página de bienvenida
- `GET /items` - Obtener todos los items
- `GET /items/{item_id}` - Obtener un item específico
- `POST /items` - Crear un nuevo item
- `PUT /items/{item_id}` - Actualizar un item existente
- `DELETE /items/{item_id}` - Eliminar un item

## Estructura del Item

```json
{
  "id": 1,
  "nombre": "Producto ejemplo",
  "precio": 29.99
}
```

## Instalación y Ejecución

### Opción 1: Ejecución Local

1. Instalar dependencias:
```bash
pip install -r requirements.txt
```

2. Ejecutar la aplicación:
```bash
python main.py
```

3. Acceder a la API:
- API: http://localhost:8000
- Documentación: http://localhost:8000/docs

### Opción 2: Con Docker

1. Construir la imagen:
```bash
docker build -t items-api .
```

2. Ejecutar el contenedor:
```bash
docker run -p 8000:8000 items-api
```

3. Acceder a la API:
- API: http://localhost:8000
- Documentación: http://localhost:8000/docs

## Ejemplos de Uso

### Crear un nuevo item
```bash
curl -X POST "http://localhost:8000/items" \
     -H "Content-Type: application/json" \
     -d '{"nombre": "Laptop", "precio": 999.99}'
```

### Obtener todos los items
```bash
curl -X GET "http://localhost:8000/items"
```

### Obtener un item específico
```bash
curl -X GET "http://localhost:8000/items/1"
```

## Documentación Interactiva

Una vez que la aplicación esté ejecutándose, puedes acceder a la documentación interactiva en:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
