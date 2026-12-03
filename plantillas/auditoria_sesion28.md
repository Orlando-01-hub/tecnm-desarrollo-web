# Bitácora de la Sesión 28 — Blindaje Web: Cross-Origin Resource Sharing (CORS)

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
<<<<<<< HEAD
**Estudiante:** [Orlando Tec Ciau]  
**Matrícula:** [23531101]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Encabezados manuales Access-Control-Allow-Origin  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La principal dificultad fue configurar manualmente los encabezados Access-Control-Allow-Origin y controlar qué dominios podían acceder a la API. También fue complicado comprender cómo funcionaba la petición OPTIONS (preflight), ya que el navegador verifica los permisos antes de realizar ciertas solicitudes. Por eso utilicé CORSMiddleware para administrar los permisos de forma segura.
=======
**Estudiante:** [Nombre completo]  
**Matrícula:** [Número de control]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué
>>>>>>> upstream/main

**Resultado esperado:** Tu CORS se verá así

> Pega aquí la salida de la celda de verificación (los casos en verde) o describe exactamente qué obtuviste.

<<<<<<< HEAD
### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Python 3.10+, FastAPI y Google Colab. |
| **Rol (R)** | Arquitecto de software especializado en APIs RESTful y seguridad web. |
| **Especificación (E)** | 	Configurar CORSMiddleware con una lista blanca de orígenes, métodos GET, POST y OPTIONS, y encabezados Content-Type y Authorization. |
| **Output (O)** | Código modular en app.py, middleware CORS y respuestas HTTP correctas. |

### 2.2 Prompt Estructurado
```text
[Actúa como un arquitecto de software senior especializado en APIs RESTful y seguridad web utilizando Python y FastAPI.

Desarrolla una API que implemente protección CORS mediante CORSMiddleware.

Requisitos técnicos:
1. Autorizar únicamente el origen https://app.ejemplo.com.
2. Permitir los métodos GET, POST y OPTIONS.
3. Permitir los encabezados Content-Type y Authorization.
4. Configurar correctamente las peticiones OPTIONS (preflight).
5. Devolver HTTP 200 al origen autorizado.
6. Evitar que los orígenes no autorizados reciban el encabezado access-control-allow-origin.
7. No utilizar allow_origins=["*"].
8. Configurar respuestas en formato JSON.
9. Organizar el código de manera clara y modular.

Entrega el código completo en app.py y explica brevemente la configuración del middleware.]
=======
```text
[Pega aquí la salida de la verificación]
>>>>>>> upstream/main
```

## 2. Criterios de aceptación

<<<<<<< HEAD
## 3. Código Devuelto por el Modelo
```%%writefile app.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="API Biblioteca - CORS Seguro")

# Lista blanca de orígenes autorizados
ORIGENES_PERMITIDOS = [
    "https://app.ejemplo.com"
]

# Configuración del middleware CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=ORIGENES_PERMITIDOS,
    allow_credentials=False,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type", "Authorization"],
)

# Ruta para consultar libros
@app.get("/api/libros")
async def obtener_libros():
    return {"libros": []}

=======
- [ ] El origen autorizado recibe permiso → HTTP 200
- [ ] El preflight autoriza el método → HTTP 200
- [ ] Un origen desconocido no recibe permiso → HTTP 200
- [ ] Se usa el middleware CORS

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | [Framework, versión, entorno] |
| **Rol** | [Papel técnico que asumió la IA] |
| **Especificación** | [Rutas, entradas, salidas, validaciones y códigos HTTP] |
| **Output** | [Formato exacto solicitado] |

### Prompt que utilicé

```text
[Pega aquí tu prompt]
>>>>>>> upstream/main
```
## Evidencia Verificada

==============================================================================

VERIFICACIÓN DEL RESULTADO · 3 casos · app.py

==============================================================================

✅ 01. El origen autorizado recibe permiso

✅ 02. El preflight autoriza el método

✅ 03. Un origen desconocido no recibe permiso

------------------------------------------------------------------------------

RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?

<<<<<<< HEAD
* [ ] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [ ] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [ ] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> Durante la verificación comprendí que una respuesta HTTP 200 no significa que todos los dominios tengan permiso para acceder a la API. La falla principal que debía evitar era autorizar orígenes desconocidos. Lo corregí configurando CORSMiddleware con una lista blanca que permite únicamente https://app.ejemplo.com y verificando que los sitios no autorizados no recibieran el encabezado access-control-allow-origin.
=======
> 
>>>>>>> upstream/main

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
- ¿Qué aprendiste al corregirlo?
- ¿Qué harías distinto la próxima vez?

> 

## 6. Evidencia

- **Commit:** [enlace al commit]
- **Cuaderno ejecutado:** [enlace al cuaderno en tu fork]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion28.html

---
<<<<<<< HEAD
**Firma digital:** [@Orlando-01-hub]
=======
**Firma digital:** [Usuario de GitHub]
>>>>>>> upstream/main
