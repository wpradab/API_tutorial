# Paso 05 - Autenticación con API Keys 🔐

## ¿Qué aprenderás?
- Qué es la autenticación y por qué es necesaria
- API Keys: el método más simple
- Headers HTTP: cómo enviar información extra en la petición
- Proteger endpoints específicos

## ¿Por qué necesitamos autenticación?

Sin autenticación, **cualquiera** puede usar tu API:
- Eliminar tus datos
- Hacer millones de peticiones (DDoS)
- Acceder a información privada

## Métodos de Autenticación (de simples a complejos)

```
API Key      → Token estático, fácil de implementar
Basic Auth   → Usuario + contraseña en header
JWT          → Token con información firmada, expira
OAuth 2.0    → Sistema complejo para apps grandes
```

## Cómo probar

```bash
# Sin API Key → Error 401
curl http://localhost:8000/privado/datos

# Con API Key válida
curl -H "X-API-Key: clave-secreta-123" http://localhost:8000/privado/datos

# API Keys disponibles de ejemplo:
# clave-secreta-123  (usuario: admin, plan: pro)
# clave-basica-456   (usuario: juan, plan: free)
```
