"""
PASO 03: Métodos HTTP - CRUD Completo
=======================================
GET → Read (Leer)
POST → Create (Crear)
PUT → Update (Actualizar)
DELETE → Delete (Eliminar)

Usamos una "base de datos" en memoria (diccionario) para simplificar.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, Dict
from datetime import datetime

app = FastAPI(title="API CRUD - Tienda de Productos", version="3.0.0")

# =====================================================
# MODELOS (Schema / Estructura de datos)
# Pydantic valida automáticamente los datos
# =====================================================

class ProductoCrear(BaseModel):
    """Modelo para CREAR un producto (el usuario envía esto)"""
    nombre: str = Field(..., min_length=1, max_length=100, description="Nombre del producto")
    precio: float = Field(..., gt=0, description="Precio (debe ser mayor a 0)")
    stock: int = Field(..., ge=0, description="Cantidad disponible")
    categoria: Optional[str] = Field(None, description="Categoría del producto")

class ProductoActualizar(BaseModel):
    """Modelo para ACTUALIZAR (todos los campos son opcionales)"""
    nombre: Optional[str] = None
    precio: Optional[float] = None
    stock: Optional[int] = None
    categoria: Optional[str] = None

class Producto(BaseModel):
    """Modelo completo del producto (lo que devuelve la API)"""
    id: int
    nombre: str
    precio: float
    stock: int
    categoria: Optional[str]
    creado_en: str


# =====================================================
# "BASE DE DATOS" en memoria
# En pasos posteriores usaremos una BD real
# =====================================================

db_productos: Dict[int, dict] = {
    1: {
        "id": 1, "nombre": "Laptop Dell", "precio": 899.99,
        "stock": 15, "categoria": "Electrónica",
        "creado_en": "2024-01-01T10:00:00"
    },
    2: {
        "id": 2, "nombre": "Mouse Inalámbrico", "precio": 29.99,
        "stock": 50, "categoria": "Periféricos",
        "creado_en": "2024-01-02T11:00:00"
    }
}
contador_id = 3  # Próximo ID a usar


# =====================================================
# ENDPOINTS CRUD
# =====================================================

# READ ALL → GET /productos
@app.get("/productos", response_model=list[Producto])
def listar_productos():
    """
    GET - Obtiene TODOS los productos.
    No requiere body, solo la URL.
    """
    return list(db_productos.values())


# READ ONE → GET /productos/{id}
@app.get("/productos/{producto_id}", response_model=Producto)
def obtener_producto(producto_id: int):
    """
    GET - Obtiene UN producto por su ID.
    """
    if producto_id not in db_productos:
        raise HTTPException(status_code=404, detail=f"Producto {producto_id} no encontrado")
    return db_productos[producto_id]


# CREATE → POST /productos
@app.post("/productos", response_model=Producto, status_code=201)
def crear_producto(producto: ProductoCrear):
    """
    POST - Crea un nuevo producto.
    El cliente envía los datos en el BODY de la petición (JSON).
    Status 201 = Created (creado exitosamente)
    """
    global contador_id
    
    nuevo_producto = {
        "id": contador_id,
        "nombre": producto.nombre,
        "precio": producto.precio,
        "stock": producto.stock,
        "categoria": producto.categoria,
        "creado_en": datetime.now().isoformat()
    }
    
    db_productos[contador_id] = nuevo_producto
    contador_id += 1
    
    return nuevo_producto


# UPDATE → PUT /productos/{id}
@app.put("/productos/{producto_id}", response_model=Producto)
def actualizar_producto(producto_id: int, datos: ProductoActualizar):
    """
    PUT - Actualiza un producto existente.
    Solo actualiza los campos que se envían (gracias a Optional).
    """
    if producto_id not in db_productos:
        raise HTTPException(status_code=404, detail=f"Producto {producto_id} no encontrado")
    
    producto_actual = db_productos[producto_id]
    
    # Actualizar solo los campos que no son None
    datos_dict = datos.model_dump(exclude_none=True)
    producto_actual.update(datos_dict)
    
    return producto_actual


# DELETE → DELETE /productos/{id}
@app.delete("/productos/{producto_id}")
def eliminar_producto(producto_id: int):
    """
    DELETE - Elimina un producto.
    Devuelve confirmación.
    """
    if producto_id not in db_productos:
        raise HTTPException(status_code=404, detail=f"Producto {producto_id} no encontrado")
    
    producto_eliminado = db_productos.pop(producto_id)
    
    return {
        "mensaje": f"Producto '{producto_eliminado['nombre']}' eliminado exitosamente",
        "id_eliminado": producto_id
    }


# EXTRA: Endpoint de estadísticas
@app.get("/estadisticas")
def estadisticas():
    """Devuelve estadísticas de la tienda"""
    if not db_productos:
        return {"total_productos": 0}
    
    precios = [p["precio"] for p in db_productos.values()]
    return {
        "total_productos": len(db_productos),
        "precio_promedio": round(sum(precios) / len(precios), 2),
        "precio_minimo": min(precios),
        "precio_maximo": max(precios),
        "total_en_stock": sum(p["stock"] for p in db_productos.values())
    }
