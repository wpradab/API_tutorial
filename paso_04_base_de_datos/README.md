# Paso 04 - API con Base de Datos SQLite 🗄️

## ¿Qué aprenderás?
- Conectar una API a una base de datos real (SQLite)
- Usar `Depends` para inyección de dependencias en FastAPI
- Queries SQL básicas (SELECT, INSERT, UPDATE, DELETE)
- Persistencia de datos (los datos no se pierden al reiniciar)

## ¿Por qué SQLite?
Es una base de datos que vive en un **archivo** (`productos.db`). No necesita servidor separado, perfecta para aprender. En producción usarías PostgreSQL o MySQL.

## Cómo correrlo

```bash
pip install fastapi uvicorn
uvicorn main:app --reload
```

Al correr, se crea automáticamente el archivo `productos.db`.

## Dependencias en FastAPI

```python
def mi_endpoint(conn = Depends(get_db)):
    # conn es la conexión a BD
    # FastAPI la crea y destruye automáticamente
```

`Depends` es como un sistema de "plug-ins" — FastAPI inyecta lo que necesitas.
