#!/usr/bin/env python3
"""
Script de prueba para todos los pasos del tutorial.
Corre este script con la API correspondiente activa.

Uso:
    python test_api.py --paso 1
    python test_api.py --paso 7 --imagen ruta/a/imagen.jpg
"""

import requests
import json
import argparse
import sys

BASE_URL = "http://localhost:8000"

def separador(titulo):
    print(f"\n{'='*50}")
    print(f"  {titulo}")
    print('='*50)

def probar_paso_1():
    separador("PASO 01: Hola Mundo")
    
    endpoints = ["/", "/saludo", "/info"]
    for ep in endpoints:
        r = requests.get(f"{BASE_URL}{ep}")
        print(f"\nGET {ep} → {r.status_code}")
        print(json.dumps(r.json(), indent=2, ensure_ascii=False))

def probar_paso_2():
    separador("PASO 02: Parámetros")
    
    pruebas = [
        ("GET", "/usuario/Juan"),
        ("GET", "/usuario/Maria/28"),
        ("GET", "/buscar?nombre=Juan"),
        ("GET", "/buscar?nombre=Juan&ciudad=Bogotá"),
        ("GET", "/calculadora/suma?a=10&b=5"),
        ("GET", "/calculadora/division?a=10&b=0"),  # Error esperado
    ]
    
    for metodo, url in pruebas:
        r = requests.get(f"{BASE_URL}{url}")
        print(f"\n{metodo} {url} → {r.status_code}")
        print(json.dumps(r.json(), indent=2, ensure_ascii=False))

def probar_paso_3():
    separador("PASO 03: CRUD")
    
    # Listar
    print("\n📋 GET /productos (listar todos)")
    r = requests.get(f"{BASE_URL}/productos")
    print(f"Status: {r.status_code} | Productos: {len(r.json())}")
    
    # Crear
    print("\n✅ POST /productos (crear)")
    nuevo = {"nombre": "Webcam HD", "precio": 49.99, "stock": 25, "categoria": "Periféricos"}
    r = requests.post(f"{BASE_URL}/productos", json=nuevo)
    id_nuevo = r.json()["id"]
    print(f"Status: {r.status_code} | Creado ID: {id_nuevo}")
    
    # Actualizar
    print(f"\n✏️  PUT /productos/{id_nuevo} (actualizar)")
    r = requests.put(f"{BASE_URL}/productos/{id_nuevo}", json={"precio": 39.99})
    print(f"Status: {r.status_code} | Nuevo precio: {r.json()['precio']}")
    
    # Eliminar
    print(f"\n🗑️  DELETE /productos/{id_nuevo} (eliminar)")
    r = requests.delete(f"{BASE_URL}/productos/{id_nuevo}")
    print(f"Status: {r.status_code} | {r.json()['mensaje']}")

def probar_paso_5():
    separador("PASO 05: Autenticación")
    
    print("\n❌ Sin API Key:")
    r = requests.get(f"{BASE_URL}/privado/perfil")
    print(f"Status: {r.status_code} | {r.json()['detail']}")
    
    print("\n✅ Con API Key válida (admin):")
    headers = {"X-API-Key": "clave-secreta-123"}
    r = requests.get(f"{BASE_URL}/privado/perfil", headers=headers)
    print(f"Status: {r.status_code}")
    print(json.dumps(r.json(), indent=2, ensure_ascii=False))
    
    print("\n🚫 Usuario free intentando crear:")
    headers_free = {"X-API-Key": "clave-basica-456"}
    r = requests.post(f"{BASE_URL}/privado/crear", headers=headers_free)
    print(f"Status: {r.status_code} | {r.json()['detail']}")

def probar_paso_7(ruta_imagen: str):
    separador("PASO 07: AlexNet")
    
    # Info del modelo
    print("\n🧠 Información del modelo:")
    r = requests.get(f"{BASE_URL}/modelo/info")
    if r.status_code == 200:
        info = r.json()
        print(f"  Modelo: {info['nombre']} ({info['año']})")
        print(f"  Parámetros: {info['parametros_totales']}")
        print(f"  Clases: {info['num_clases']}")
        print(f"  Dispositivo: {info['dispositivo']}")
    
    # Clasificar imagen
    print(f"\n🖼️  Clasificando: {ruta_imagen}")
    with open(ruta_imagen, "rb") as f:
        files = {"archivo": (ruta_imagen, f, "image/jpeg")}
        r = requests.post(f"{BASE_URL}/clasificar?top_k=5", files=files)
    
    if r.status_code == 200:
        resultado = r.json()
        print(f"  ⏱️  Tiempo de inferencia: {resultado['tiempo_inferencia_ms']}ms")
        print(f"\n  Top 5 predicciones:")
        for i, pred in enumerate(resultado["predicciones"], 1):
            barra = "█" * int(pred["confianza"] / 2)
            print(f"  {i}. {pred['clase']:<40} {pred['confianza']:>6.2f}% {barra}")
    else:
        print(f"Error: {r.status_code} - {r.json()}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Prueba los pasos del tutorial de APIs")
    parser.add_argument("--paso", type=int, required=True, choices=[1,2,3,4,5,6,7])
    parser.add_argument("--imagen", type=str, help="Ruta a imagen (para paso 7)")
    args = parser.parse_args()
    
    funciones = {
        1: probar_paso_1,
        2: probar_paso_2,
        3: probar_paso_3,
        5: probar_paso_5,
    }
    
    if args.paso == 7:
        if not args.imagen:
            print("⚠️  Para el paso 7 necesitas: --imagen ruta/a/imagen.jpg")
            sys.exit(1)
        probar_paso_7(args.imagen)
    elif args.paso in funciones:
        funciones[args.paso]()
    else:
        print(f"Prueba del paso {args.paso} no implementada en este script.")
        print("Usa los docs en http://localhost:8000/docs")
