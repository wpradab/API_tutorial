"""
PASO 01: Tu primera API - Hola Mundo
=====================================
FastAPI es un framework moderno y rápido para construir APIs con Python.
"""

from fastapi import FastAPI

# 1. Crear la aplicación
#    Esta es la "app" - el objeto central de tu API
app = FastAPI(
    title="Mi Primera API",
    description="Aprendiendo APIs desde cero 🚀",
    version="1.0.0"
)


# 2. Crear una "ruta" o "endpoint"
#    @app.get("/") significa: "cuando alguien haga GET a la ruta /, ejecuta esta función"
@app.get("/")
def raiz():
    """
    La ruta raíz de la API.
    Siempre devuelve un JSON con información básica.
    """
    return {
        "mensaje": "¡Bienvenido a tu primera API!",
        "estado": "funcionando",
        "siguiente_paso": "/saludo"
    }


# 3. Otro endpoint simple
@app.get("/saludo")
def saludar():
    """
    Devuelve un saludo simple.
    """
    return {
        "mensaje": "¡Hola Mundo desde una API!",
        "tecnologia": "FastAPI",
        "lenguaje": "Python"
    }


# 4. Endpoint con información del sistema
@app.get("/info")
def informacion():
    """
    Devuelve información sobre esta API.
    """
    return {
        "nombre": "API Tutorial",
        "paso": 1,
        "descripcion": "Primera API funcional",
        "endpoints_disponibles": ["/", "/saludo", "/info"]
    }


# ============================================================
# Para correr: uvicorn main:app --reload
# Documentación automática: http://localhost:8000/docs
# ============================================================
