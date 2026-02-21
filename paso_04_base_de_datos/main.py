"""
PASO 04: API con Base de Datos Real (SQLite)
=============================================
Ahora en vez de guardar datos en un diccionario (que se pierde al reiniciar),
usamos SQLite - una base de datos real que persiste en un archivo.

Usamos SQLAlchemy como ORM (Object-Relational Mapper) para interactuar
con la BD sin escribir SQL directamente.
"""

from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
import sqlite3
import os

app = FastAPI(title="API con Base de Datos", version="4.0.0")

# =====================================================
# CONFIGURACIÓN DE BASE DE DATOS
# =====================================================

DB_FILE = "productos.db"

def get_db():
    """Obtiene una conexión a la base de datos."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row  # Permite acceder por nombre de columna
    try:
        yield conn
    finally:
        conn.close()

def inicializar_db():
    """Crea las tablas si no existen."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            precio REAL NOT NULL,
            stock INTEGER NOT NULL DEFAULT 0,
            categoria TEXT,
            creado_en TEXT DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Insertar datos de ejemplo si la tabla está vacía
    cursor.execute("SELECT COUNT(*) FROM productos")
    if cursor.fetchone()[0] == 0:
        cursor.executemany(
            "INSERT INTO productos (nombre, precio, stock, categoria) VALUES (?, ?, ?, ?)",
            [
                ("Laptop Dell", 899.99, 15, "Electrónica"),
                ("Mouse Inalámbrico", 29.99, 50, "Periféricos"),
                ("Teclado Mecánico", 79.99, 30, "Periféricos"),
            ]
        )
    
    conn.commit()
    conn.close()

# Inicializar BD al arrancar
inicializar_db()


# =====================================================
# MODELOS
# =====================================================

class ProductoCrear(BaseModel):
    nombre: str = Field(..., min_length=1)
    precio: float = Field(..., gt=0)
    stock: int = Field(0, ge=0)
    categoria: Optional[str] = None

class ProductoActualizar(BaseModel):
    nombre: Optional[str] = None
    precio: Optional[float] = None
    stock: Optional[int] = None
    categoria: Optional[str] = None


# =====================================================
# ENDPOINTS
# =====================================================

@app.get("/productos")
def listar_productos(
    conn: sqlite3.Connection = Depends(get_db),
    categoria: Optional[str] = None,
    limite: int = 100
):
    """Lista productos con filtros opcionales."""
    cursor = conn.cursor()
    
    if categoria:
        cursor.execute(
            "SELECT * FROM productos WHERE categoria = ? LIMIT ?",
            (categoria, limite)
        )
    else:
        cursor.execute("SELECT * FROM productos LIMIT ?", (limite,))
    
    productos = [dict(row) for row in cursor.fetchall()]
    return {"total": len(productos), "productos": productos}


@app.get("/productos/{producto_id}")
def obtener_producto(producto_id: int, conn: sqlite3.Connection = Depends(get_db)):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos WHERE id = ?", (producto_id,))
    producto = cursor.fetchone()
    
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    
    return dict(producto)


@app.post("/productos", status_code=201)
def crear_producto(producto: ProductoCrear, conn: sqlite3.Connection = Depends(get_db)):
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO productos (nombre, precio, stock, categoria) VALUES (?, ?, ?, ?)",
        (producto.nombre, producto.precio, producto.stock, producto.categoria)
    )
    conn.commit()
    
    nuevo_id = cursor.lastrowid
    cursor.execute("SELECT * FROM productos WHERE id = ?", (nuevo_id,))
    return dict(cursor.fetchone())


@app.put("/productos/{producto_id}")
def actualizar_producto(
    producto_id: int,
    datos: ProductoActualizar,
    conn: sqlite3.Connection = Depends(get_db)
):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos WHERE id = ?", (producto_id,))
    if not cursor.fetchone():
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    
    # Construir query dinámico
    campos = {k: v for k, v in datos.model_dump().items() if v is not None}
    if not campos:
        raise HTTPException(status_code=400, detail="No se enviaron datos para actualizar")
    
    set_clause = ", ".join([f"{k} = ?" for k in campos.keys()])
    valores = list(campos.values()) + [producto_id]
    
    cursor.execute(f"UPDATE productos SET {set_clause} WHERE id = ?", valores)
    conn.commit()
    
    cursor.execute("SELECT * FROM productos WHERE id = ?", (producto_id,))
    return dict(cursor.fetchone())


@app.delete("/productos/{producto_id}")
def eliminar_producto(producto_id: int, conn: sqlite3.Connection = Depends(get_db)):
    cursor = conn.cursor()
    cursor.execute("SELECT nombre FROM productos WHERE id = ?", (producto_id,))
    producto = cursor.fetchone()
    
    if not producto:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    
    cursor.execute("DELETE FROM productos WHERE id = ?", (producto_id,))
    conn.commit()
    
    return {"mensaje": f"Producto '{producto['nombre']}' eliminado", "id": producto_id}


@app.get("/categorias")
def listar_categorias(conn: sqlite3.Connection = Depends(get_db)):
    """Devuelve todas las categorías únicas."""
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT categoria FROM productos WHERE categoria IS NOT NULL")
    return {"categorias": [row[0] for row in cursor.fetchall()]}
