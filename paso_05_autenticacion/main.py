"""
PASO 05: Autenticación con API Keys
=====================================
Las API Keys son como contraseñas: el cliente las envía en cada petición
para demostrar que tiene permiso de usar la API.

Se envían en el HEADER de la petición:
    X-API-Key: mi-clave-secreta
"""

from fastapi import FastAPI, HTTPException, Security, Depends
from fastapi.security import APIKeyHeader
from typing import Optional
import hashlib

app = FastAPI(title="API con Autenticación", version="5.0.0")

# =====================================================
# CONFIGURACIÓN DE API KEYS
# En producción estas estarían en una BD o variables de entorno
# =====================================================

# Base de datos simulada de API Keys
CLAVES_VALIDAS = {
    "clave-secreta-123": {
        "usuario": "admin",
        "plan": "pro",
        "limite_requests": 10000,
        "permisos": ["leer", "escribir", "eliminar"]
    },
    "clave-basica-456": {
        "usuario": "juan",
        "plan": "free",
        "limite_requests": 100,
        "permisos": ["leer"]
    },
    "clave-empresa-789": {
        "usuario": "empresa_xyz",
        "plan": "enterprise",
        "limite_requests": 1000000,
        "permisos": ["leer", "escribir", "eliminar", "admin"]
    }
}

# Define qué header buscar para la API Key
api_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)


# =====================================================
# FUNCIONES DE AUTENTICACIÓN (Dependencias)
# =====================================================

def verificar_api_key(api_key: str = Security(api_key_header)):
    """
    Verifica que la API Key sea válida.
    Se usa como dependencia en los endpoints protegidos.
    """
    if not api_key:
        raise HTTPException(
            status_code=401,
            detail="API Key requerida. Envíala en el header: X-API-Key: tu-clave",
            headers={"WWW-Authenticate": "ApiKey"}
        )
    
    if api_key not in CLAVES_VALIDAS:
        raise HTTPException(
            status_code=403,
            detail="API Key inválida o expirada"
        )
    
    return CLAVES_VALIDAS[api_key]


def requiere_permiso(permiso: str):
    """
    Factory de dependencias: crea una dependencia que verifica un permiso específico.
    
    Uso: Depends(requiere_permiso("eliminar"))
    """
    def verificar(usuario_info = Depends(verificar_api_key)):
        if permiso not in usuario_info["permisos"]:
            raise HTTPException(
                status_code=403,
                detail=f"Tu plan '{usuario_info['plan']}' no tiene permiso para '{permiso}'"
            )
        return usuario_info
    return verificar


# =====================================================
# ENDPOINTS PÚBLICOS (sin autenticación)
# =====================================================

@app.get("/")
def raiz():
    """Endpoint público - cualquiera puede acceder"""
    return {
        "mensaje": "API con autenticación",
        "endpoints_publicos": ["/", "/estado"],
        "endpoints_privados": ["/privado/*"],
        "como_autenticarse": "Envía el header: X-API-Key: tu-clave"
    }


@app.get("/estado")
def estado():
    """Endpoint público de salud"""
    return {"estado": "operacional", "version": "5.0.0"}


# =====================================================
# ENDPOINTS PRIVADOS (requieren autenticación)
# =====================================================

@app.get("/privado/perfil")
def ver_perfil(usuario = Depends(verificar_api_key)):
    """
    Solo accesible con API Key válida.
    Muestra información del usuario autenticado.
    """
    return {
        "mensaje": f"¡Hola, {usuario['usuario']}!",
        "tu_plan": usuario["plan"],
        "tus_permisos": usuario["permisos"],
        "limite_requests": usuario["limite_requests"]
    }


@app.get("/privado/datos")
def ver_datos(usuario = Depends(verificar_api_key)):
    """Cualquier usuario autenticado puede leer datos."""
    return {
        "datos_secretos": [1, 2, 3, 4, 5],
        "accedido_por": usuario["usuario"],
        "mensaje": "Estos datos son solo para usuarios autenticados"
    }


@app.post("/privado/crear")
def crear_algo(usuario = Depends(requiere_permiso("escribir"))):
    """
    Solo usuarios con permiso 'escribir' pueden acceder.
    Los usuarios 'free' no pueden usar este endpoint.
    """
    return {
        "mensaje": f"Creado por {usuario['usuario']}",
        "plan_requerido": "pro o enterprise"
    }


@app.delete("/privado/eliminar/{item_id}")
def eliminar_algo(
    item_id: int,
    usuario = Depends(requiere_permiso("eliminar"))
):
    """Solo usuarios pro/enterprise pueden eliminar."""
    return {
        "mensaje": f"Item {item_id} eliminado por {usuario['usuario']}",
        "advertencia": "¡Esta acción es irreversible!"
    }


# =====================================================
# ENDPOINT DE ADMINISTRACIÓN
# =====================================================

@app.get("/admin/usuarios")
def listar_usuarios(usuario = Depends(requiere_permiso("admin"))):
    """Solo admins pueden ver esto."""
    return {
        "usuarios_registrados": len(CLAVES_VALIDAS),
        "lista": [{"usuario": v["usuario"], "plan": v["plan"]} 
                  for v in CLAVES_VALIDAS.values()]
    }
