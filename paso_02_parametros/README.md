# Paso 02 - Parámetros en la URL 🔍

## ¿Qué aprenderás?
- **Path parameters**: Variables dentro de la URL → `/usuario/{nombre}`
- **Query parameters**: Variables después del `?` → `/buscar?nombre=Juan&edad=25`
- Cómo validar y tipar parámetros automáticamente

## Tipos de Parámetros

### Path Parameters (en la ruta)
```
GET /usuario/Juan
              ^^^^
              Este es el path parameter
```

### Query Parameters (después del ?)
```
GET /buscar?nombre=Juan&ciudad=Bogotá
           ^^^^^^^^^^^^^^^^^^^^^
           Estos son query parameters
```

## Cómo probarlo

```bash
uvicorn main:app --reload
```

Prueba estas URLs:
- `http://localhost:8000/usuario/Juan`
- `http://localhost:8000/usuario/Maria/30`
- `http://localhost:8000/buscar?nombre=Juan`
- `http://localhost:8000/buscar?nombre=Juan&ciudad=Bogota`
- `http://localhost:8000/calculadora/suma?a=10&b=5`
