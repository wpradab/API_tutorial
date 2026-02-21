# Paso 06 - API que Procesa Imágenes 🖼️

## ¿Qué aprenderás?
- Subir archivos (multipart/form-data) a una API
- Procesar imágenes con Pillow
- Devolver imágenes procesadas como respuesta
- Validar tipos de archivo

## Instalación

```bash
pip install fastapi uvicorn pillow python-multipart
```

## Cómo probarlo

```bash
# Subir imagen y obtener info
curl -X POST http://localhost:8000/imagen/info \
  -F "archivo=@mi_foto.jpg"

# Convertir a escala de grises
curl -X POST http://localhost:8000/imagen/gris \
  -F "archivo=@mi_foto.jpg" \
  --output resultado.jpg

# Redimensionar
curl -X POST "http://localhost:8000/imagen/redimensionar?ancho=300&alto=200" \
  -F "archivo=@mi_foto.jpg" \
  --output resultado.jpg
```

## Formatos soportados

JPG, PNG, BMP, WEBP, GIF

## Preparación para Visión Computacional

Este paso es fundamental antes de AlexNet porque:
1. Aprenderás a recibir imágenes en una API
2. Sabrás cómo preprocesarlas (resize, normalizar)
3. Entenderás cómo devolver resultados visuales
