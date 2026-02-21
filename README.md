# 🚀 Aprende APIs desde Cero hasta Computer Vision con AlexNet

Este repositorio te enseña paso a paso qué es una API REST, cómo funciona, y cómo desplegar un modelo de visión computacional (AlexNet) como un servicio web.

---

## 📚 Estructura del Repositorio

```
api-tutorial/
├── paso_01_hola_mundo/       → Tu primera API (GET simple)
├── paso_02_parametros/       → Parámetros en URL y query strings
├── paso_03_metodos_http/     → GET, POST, PUT, DELETE
├── paso_04_base_de_datos/    → API con persistencia (SQLite)
├── paso_05_autenticacion/    → API Keys y JWT básico
├── paso_06_vision_simple/    → API que procesa imágenes
└── paso_07_alexnet_completo/ → AlexNet completo con PyTorch
```

## 🛠 Requisitos

```bash
pip install fastapi uvicorn pillow torch torchvision python-jose python-multipart
```

## 🎯 ¿Qué es una API?

Una **API (Application Programming Interface)** es como un **menú de restaurante**:
- El cliente (tú) hace un **pedido** (request)
- El mesero (API) lleva el pedido a la cocina (servidor)
- La cocina prepara la **respuesta** (response)
- El mesero trae tu comida de vuelta

En términos técnicos: es un contrato entre aplicaciones para intercambiar datos.

---

## 🗺 Roadmap de Aprendizaje

| Paso | Concepto | Dificultad |
|------|----------|-----------|
| 01 | Hola Mundo (GET) | ⭐ |
| 02 | Parámetros URL y Query | ⭐⭐ |
| 03 | Métodos HTTP (CRUD) | ⭐⭐ |
| 04 | Base de datos SQLite | ⭐⭐⭐ |
| 05 | Autenticación con API Key | ⭐⭐⭐ |
| 06 | Procesamiento de imágenes | ⭐⭐⭐⭐ |
| 07 | AlexNet en producción | ⭐⭐⭐⭐⭐ |

---

Empieza por `paso_01_hola_mundo/` y lee el README de cada carpeta. ¡Buena suerte! 🎉
