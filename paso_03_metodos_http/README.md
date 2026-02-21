# Paso 03 - Métodos HTTP y CRUD 🔄

## ¿Qué aprenderás?
- Los 4 métodos HTTP principales: GET, POST, PUT, DELETE
- Qué es CRUD (Create, Read, Update, Delete)
- Cómo enviar datos en el cuerpo (body) de una petición
- Cómo usar Pydantic para validar datos

## Los Métodos HTTP

| Método | CRUD | Uso | Ejemplo |
|--------|------|-----|---------|
| GET    | Read | Obtener datos | `GET /productos` |
| POST   | Create | Crear nuevo | `POST /productos` |
| PUT    | Update | Actualizar completo | `PUT /productos/1` |
| DELETE | Delete | Eliminar | `DELETE /productos/1` |

## Probar con curl

```bash
# GET - Listar todos
curl http://localhost:8000/productos

# POST - Crear nuevo
curl -X POST http://localhost:8000/productos \
  -H "Content-Type: application/json" \
  -d '{"nombre": "Laptop", "precio": 999.99, "stock": 10}'

# PUT - Actualizar
curl -X PUT http://localhost:8000/productos/1 \
  -H "Content-Type: application/json" \
  -d '{"nombre": "Laptop Pro", "precio": 1299.99, "stock": 5}'

# DELETE - Eliminar
curl -X DELETE http://localhost:8000/productos/1
```

O usa la documentación en `http://localhost:8000/docs` (más fácil)
