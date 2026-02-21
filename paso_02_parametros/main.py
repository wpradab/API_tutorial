"""
PASO 02: Parámetros en la URL
===============================
Aprenderemos a pasar información a nuestra API a través de la URL.
Hay dos formas: path parameters y query parameters.
"""

from fastapi import FastAPI, HTTPException
from typing import Optional

app = FastAPI(title="API con Parámetros", version="2.0.0")


# =====================================================
# PATH PARAMETERS - Variables DENTRO de la ruta
# =====================================================

@app.get("/usuario/{nombre}")
def obtener_usuario(nombre: str):
    """
    {nombre} es un PATH PARAMETER.
    FastAPI lo extrae automáticamente de la URL.
    
    Ejemplo: GET /usuario/Juan → nombre = "Juan"
    """
    return {
        "saludo": f"¡Hola, {nombre}!",
        "tipo_parametro": "path parameter",
        "url_usada": f"/usuario/{nombre}"
    }


@app.get("/usuario/{nombre}/{edad}")
def obtener_usuario_con_edad(nombre: str, edad: int):
    """
    Puedes tener múltiples path parameters.
    FastAPI también valida los tipos automáticamente.
    Si edad no es un número, dará error automáticamente.
    
    Ejemplo: GET /usuario/Juan/25
    """
    if edad < 0 or edad > 150:
        # HTTPException es la forma correcta de devolver errores
        raise HTTPException(status_code=400, detail="La edad debe estar entre 0 y 150")
    
    return {
        "nombre": nombre,
        "edad": edad,
        "es_mayor_de_edad": edad >= 18,
        "mensaje": f"{nombre} tiene {edad} años"
    }


# =====================================================
# QUERY PARAMETERS - Variables DESPUÉS del ?
# =====================================================

@app.get("/buscar")
def buscar_usuario(
    nombre: str,                    # Requerido
    ciudad: Optional[str] = None,  # Opcional (None por defecto)
    limite: int = 10                # Opcional con valor por defecto
):
    """
    Los parámetros que NO están en la ruta son QUERY PARAMETERS.
    
    Ejemplo: GET /buscar?nombre=Juan&ciudad=Bogota&limite=5
    
    - nombre: REQUERIDO (sin valor por defecto)
    - ciudad: OPCIONAL (puede omitirse)
    - limite: OPCIONAL con valor por defecto de 10
    """
    resultado = {
        "buscando": nombre,
        "limite": limite,
        "resultados_simulados": []
    }
    
    # Simular base de datos
    usuarios_falsos = [
        {"nombre": "Juan", "ciudad": "Bogotá"},
        {"nombre": "María", "ciudad": "Medellín"},
        {"nombre": "Carlos", "ciudad": "Bogotá"},
        {"nombre": "Juan Pablo", "ciudad": "Cali"},
    ]
    
    # Filtrar
    filtrados = [u for u in usuarios_falsos if nombre.lower() in u["nombre"].lower()]
    if ciudad:
        filtrados = [u for u in filtrados if u["ciudad"].lower() == ciudad.lower()]
    
    resultado["resultados_simulados"] = filtrados[:limite]
    resultado["total_encontrados"] = len(filtrados)
    
    if ciudad:
        resultado["filtro_ciudad"] = ciudad
    
    return resultado


# =====================================================
# COMBINACIÓN: Path + Query Parameters
# =====================================================

@app.get("/calculadora/{operacion}")
def calculadora(
    operacion: str,
    a: float,
    b: float
):
    """
    Combina path parameter (operacion) con query parameters (a, b).
    
    Ejemplos:
    - GET /calculadora/suma?a=10&b=5
    - GET /calculadora/resta?a=10&b=3
    - GET /calculadora/multiplicacion?a=4&b=7
    - GET /calculadora/division?a=10&b=2
    """
    operaciones_validas = ["suma", "resta", "multiplicacion", "division"]
    
    if operacion not in operaciones_validas:
        raise HTTPException(
            status_code=400,
            detail=f"Operación no válida. Usa: {operaciones_validas}"
        )
    
    if operacion == "suma":
        resultado = a + b
        simbolo = "+"
    elif operacion == "resta":
        resultado = a - b
        simbolo = "-"
    elif operacion == "multiplicacion":
        resultado = a * b
        simbolo = "×"
    elif operacion == "division":
        if b == 0:
            raise HTTPException(status_code=400, detail="No se puede dividir entre 0")
        resultado = a / b
        simbolo = "÷"
    
    return {
        "operacion": operacion,
        "a": a,
        "b": b,
        "formula": f"{a} {simbolo} {b} = {resultado}",
        "resultado": resultado
    }
