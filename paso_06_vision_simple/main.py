"""
PASO 06: API que procesa imágenes
===================================
Aprendemos a recibir imágenes, procesarlas y devolver resultados.
Este es el puente entre APIs de texto y APIs de visión computacional.

Requiere: pip install pillow python-multipart
"""

from fastapi import FastAPI, UploadFile, File, HTTPException, Query
from fastapi.responses import StreamingResponse, JSONResponse
from PIL import Image, ImageFilter, ImageEnhance
import io
import json

app = FastAPI(title="API de Procesamiento de Imágenes", version="6.0.0")

# Formatos permitidos
FORMATOS_PERMITIDOS = {"image/jpeg", "image/png", "image/bmp", "image/webp"}
EXTENSIONES_PERMITIDAS = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}


# =====================================================
# FUNCIÓN AUXILIAR
# =====================================================

def validar_imagen(archivo: UploadFile) -> Image.Image:
    """
    Valida y abre una imagen subida.
    Lanza HTTPException si no es válida.
    """
    # Verificar tipo de contenido
    if archivo.content_type not in FORMATOS_PERMITIDOS:
        raise HTTPException(
            status_code=400,
            detail=f"Formato no soportado: {archivo.content_type}. "
                   f"Usa: {FORMATOS_PERMITIDOS}"
        )
    
    # Leer bytes y abrir con Pillow
    contenido = archivo.file.read()
    try:
        imagen = Image.open(io.BytesIO(contenido))
        return imagen
    except Exception:
        raise HTTPException(status_code=400, detail="No se pudo abrir la imagen")


def imagen_a_bytes(imagen: Image.Image, formato: str = "JPEG") -> bytes:
    """Convierte una imagen PIL a bytes."""
    buffer = io.BytesIO()
    # Convertir a RGB si es necesario (para JPEG)
    if formato == "JPEG" and imagen.mode in ("RGBA", "P"):
        imagen = imagen.convert("RGB")
    imagen.save(buffer, format=formato)
    buffer.seek(0)
    return buffer.getvalue()


# =====================================================
# ENDPOINTS
# =====================================================

@app.get("/")
def raiz():
    return {
        "api": "Procesamiento de Imágenes",
        "endpoints": {
            "POST /imagen/info": "Información de la imagen",
            "POST /imagen/gris": "Convertir a escala de grises",
            "POST /imagen/redimensionar": "Redimensionar imagen",
            "POST /imagen/rotar": "Rotar imagen",
            "POST /imagen/filtro": "Aplicar filtros",
            "POST /imagen/thumbnail": "Crear miniatura"
        }
    }


@app.post("/imagen/info")
async def obtener_info(archivo: UploadFile = File(...)):
    """
    Recibe una imagen y devuelve su información.
    NO devuelve imagen, devuelve JSON con metadatos.
    """
    imagen = validar_imagen(archivo)
    
    return {
        "nombre_archivo": archivo.filename,
        "formato": imagen.format,
        "modo_color": imagen.mode,
        "ancho_px": imagen.size[0],
        "alto_px": imagen.size[1],
        "total_pixeles": imagen.size[0] * imagen.size[1],
        "canales": len(imagen.getbands()),
        "info_extra": dict(imagen.info) if imagen.info else {}
    }


@app.post("/imagen/gris")
async def convertir_a_gris(archivo: UploadFile = File(...)):
    """
    Convierte la imagen a escala de grises.
    Devuelve la imagen procesada (no JSON).
    
    Esta es la base del preprocesamiento en CV:
    muchos modelos trabajan con imágenes en escala de grises.
    """
    imagen = validar_imagen(archivo)
    
    # Convertir a escala de grises
    imagen_gris = imagen.convert("L")
    
    # Devolver como streaming response (imagen, no JSON)
    imagen_bytes = imagen_a_bytes(imagen_gris, "PNG")
    
    return StreamingResponse(
        io.BytesIO(imagen_bytes),
        media_type="image/png",
        headers={"Content-Disposition": f"attachment; filename=gris_{archivo.filename}"}
    )


@app.post("/imagen/redimensionar")
async def redimensionar(
    archivo: UploadFile = File(...),
    ancho: int = Query(224, gt=0, le=4096, description="Ancho en píxeles"),
    alto: int = Query(224, gt=0, le=4096, description="Alto en píxeles"),
    mantener_proporcion: bool = Query(True, description="Mantener relación de aspecto")
):
    """
    Redimensiona la imagen.
    
    IMPORTANTE: AlexNet necesita imágenes de 224x224 píxeles.
    Este endpoint es exactamente lo que usaremos para preparar imágenes para el modelo.
    
    Prueba: /imagen/redimensionar?ancho=224&alto=224
    """
    imagen = validar_imagen(archivo)
    
    if mantener_proporcion:
        imagen.thumbnail((ancho, alto), Image.Resampling.LANCZOS)
    else:
        imagen = imagen.resize((ancho, alto), Image.Resampling.LANCZOS)
    
    imagen_bytes = imagen_a_bytes(imagen, "JPEG")
    
    return StreamingResponse(
        io.BytesIO(imagen_bytes),
        media_type="image/jpeg",
        headers={
            "X-Original-Size": f"{archivo.filename}",
            "X-New-Size": f"{imagen.size[0]}x{imagen.size[1]}"
        }
    )


@app.post("/imagen/rotar")
async def rotar(
    archivo: UploadFile = File(...),
    angulo: float = Query(..., description="Ángulo en grados (ej: 90, 180, 270)")
):
    """Rota la imagen el número de grados indicado."""
    imagen = validar_imagen(archivo)
    imagen_rotada = imagen.rotate(angulo, expand=True)
    imagen_bytes = imagen_a_bytes(imagen_rotada, "PNG")
    
    return StreamingResponse(io.BytesIO(imagen_bytes), media_type="image/png")


@app.post("/imagen/filtro/{tipo_filtro}")
async def aplicar_filtro(
    tipo_filtro: str,
    archivo: UploadFile = File(...)
):
    """
    Aplica diferentes filtros a la imagen.
    
    Filtros disponibles: suavizar, enfocar, bordes, desenfoque
    
    Los filtros de detección de bordes son la base de las
    primeras capas de las CNNs como AlexNet.
    """
    filtros = {
        "suavizar": ImageFilter.SMOOTH,
        "enfocar": ImageFilter.SHARPEN,
        "bordes": ImageFilter.FIND_EDGES,
        "desenfoque": ImageFilter.GaussianBlur(radius=3),
        "relieve": ImageFilter.EMBOSS,
    }
    
    if tipo_filtro not in filtros:
        raise HTTPException(
            status_code=400,
            detail=f"Filtro no válido. Opciones: {list(filtros.keys())}"
        )
    
    imagen = validar_imagen(archivo)
    
    # Los filtros de bordes funcionan mejor en escala de grises
    if tipo_filtro == "bordes":
        imagen = imagen.convert("L")
    
    imagen_filtrada = imagen.filter(filtros[tipo_filtro])
    imagen_bytes = imagen_a_bytes(imagen_filtrada, "PNG")
    
    return StreamingResponse(io.BytesIO(imagen_bytes), media_type="image/png")


@app.post("/imagen/preprocesar_cv")
async def preprocesar_para_vision_computacional(
    archivo: UploadFile = File(...),
    tamaño: int = Query(224, description="Tamaño (AlexNet usa 224)")
):
    """
    Preprocesa una imagen como lo haría un modelo de visión computacional.
    
    Este endpoint simula el preprocesamiento de AlexNet:
    1. Redimensionar a 224x224
    2. Convertir a RGB
    3. Devolver estadísticas de la imagen preprocesada
    
    En el Paso 07 haremos esto con PyTorch y la pasaremos al modelo real.
    """
    imagen = validar_imagen(archivo)
    
    # Paso 1: Convertir a RGB (AlexNet espera 3 canales)
    imagen_rgb = imagen.convert("RGB")
    
    # Paso 2: Redimensionar a 224x224
    imagen_224 = imagen_rgb.resize((tamaño, tamaño), Image.Resampling.LANCZOS)
    
    # Paso 3: Obtener estadísticas (simular normalización)
    import numpy as np
    pixels = list(imagen_224.getdata())
    pixels_np = [list(p) for p in pixels]
    
    # Calcular media por canal (R, G, B)
    r_vals = [p[0] for p in pixels_np]
    g_vals = [p[1] for p in pixels_np]
    b_vals = [p[2] for p in pixels_np]
    
    # ImageNet normalization stats (usadas en AlexNet)
    imagenet_mean = [0.485, 0.456, 0.406]
    imagenet_std = [0.229, 0.224, 0.225]
    
    return {
        "preprocesamiento_aplicado": {
            "1_conversion_rgb": "✅ Convertida a RGB (3 canales)",
            "2_redimension": f"✅ Redimensionada a {tamaño}x{tamaño}",
            "3_normalizacion": "✅ Lista para normalizar con stats de ImageNet"
        },
        "estadisticas_imagen": {
            "tamaño_final": f"{tamaño}x{tamaño}",
            "canales": 3,
            "media_canal_R": round(sum(r_vals) / len(r_vals), 2),
            "media_canal_G": round(sum(g_vals) / len(g_vals), 2),
            "media_canal_B": round(sum(b_vals) / len(b_vals), 2),
        },
        "normalizacion_imagenet": {
            "media": imagenet_mean,
            "std": imagenet_std,
            "descripcion": "En el Paso 07 usaremos estos valores con PyTorch"
        },
        "siguiente_paso": "Paso 07: Pasar esta imagen a AlexNet y obtener predicciones"
    }
