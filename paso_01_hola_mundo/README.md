# Paso 01 - Hola Mundo 👋

## ¿Qué aprenderás?
- Qué es FastAPI
- Cómo crear tu primera ruta GET
- Cómo correr un servidor local
- Cómo probar tu API desde el navegador

## Conceptos Clave

**Endpoint**: Una URL específica de tu API. Ejemplo: `http://localhost:8000/saludo`  
**GET**: El método HTTP más simple, sirve para *obtener* información.  
**JSON**: El formato de datos que usan las APIs (JavaScript Object Notation).

## Cómo correrlo

```bash
cd paso_01_hola_mundo
uvicorn main:app --reload
```

Luego abre tu navegador en:
- `http://localhost:8000/` → Raíz
- `http://localhost:8000/saludo` → Saludo
- `http://localhost:8000/docs` → Documentación automática ✨

## Conceptos Visuales

```
Cliente (Navegador)         Servidor (FastAPI)
       |                           |
       |  GET /saludo              |
       |-------------------------->|
       |                           |
       |  {"mensaje": "Hola"}      |
       |<--------------------------|
       |                           |
```
