# Bitácora de la Sesión 08 — Respuestas Semánticas y Excepciones HTTP Personalizadas

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
<<<<<<< HEAD
**Estudiante:** [Orlando Tec Ciau]  
**Matrícula:** [23531101]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Lanzamiento manual de excepciones estructuradas  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> Tuve dificultad para controlar los errores de validación y responder con códigos HTTP correctos. También me costó identificar por qué un libro válido respondía 422 cuando faltaban algunos campos.
=======
**Estudiante:** [Nombre completo]  
**Matrícula:** [Número de control]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué
>>>>>>> upstream/main

**Resultado esperado:** Tus errores se verán exactamente así

> Pega aquí la salida de la celda de verificación (los casos en verde) o describe exactamente qué obtuviste.

```text
<<<<<<< HEAD
[Actúa como desarrollador experto en Python y FastAPI.
Ayúdame a corregir una API de biblioteca que permita
consultar y registrar libros.

Implementa excepciones personalizadas para libros
inexistentes y un manejador global para errores
de validación.

Utiliza respuestas JSON y códigos HTTP correctos:
200 para consultas, 201 para registros, 404 para
libros inexistentes y 422 para datos inválidos.

Los campos precio y disponible deben tener valores
predeterminados si no se envían.

Entrega el código completo, modular y funcional.]
=======
[Pega aquí la salida de la verificación]
>>>>>>> upstream/main
```

## 2. Criterios de aceptación

<<<<<<< HEAD
## 3. Código Devuelto por el Modelo
```python
# %%writefile app.py

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from pydantic import BaseModel, Field

app = FastAPI(title="Biblioteca API")

# Datos iniciales
libros = {
    1: {
        "id": 1,
        "titulo": "Rayuela",
        "anio": 1963,
        "precio": 250.50,
        "disponible": True
    }
}

siguiente_id = 2


# Modelo de entrada
class LibroEntrada(BaseModel):
    titulo: str = Field(min_length=1)
    anio: int
    precio: float = 0.0
    disponible: bool = True


# Excepción personalizada
class LibroNoEncontrado(Exception):
    def __init__(self, libro_id: int):
        self.libro_id = libro_id


# Manejador para libros inexistentes
@app.exception_handler(LibroNoEncontrado)
async def manejar_libro_no_encontrado(
    request: Request, exc: LibroNoEncontrado
):
    return JSONResponse(
        status_code=404,
        content={
            "error": {
                "codigo": "NO_ENCONTRADO",
                "mensaje": f"El libro {exc.libro_id} no existe"
            }
        }
    )


# Manejador global de errores de validación
@app.exception_handler(RequestValidationError)
async def manejar_error_validacion(
    request: Request, exc: RequestValidationError
):
    return JSONResponse(
        status_code=422,
        content={
            "error": {
                "codigo": "VALIDACION",
                "mensaje": "Revisa los datos enviados"
            }
        }
    )


# Consultar un libro
@app.get("/api/libros/{libro_id}")
async def obtener_libro(libro_id: int):
    if libro_id not in libros:
        raise LibroNoEncontrado(libro_id)

    return libros[libro_id]


# Registrar un libro
@app.post("/api/libros", status_code=201)
async def crear_libro(libro: LibroEntrada):
    global siguiente_id

    nuevo_libro = {
        "id": siguiente_id,
        **libro.model_dump()
    }

    libros[siguiente_id] = nuevo_libro
    siguiente_id += 1

    return nuevo_libro
=======
- [ ] Un libro existente responde 200 → HTTP 200
- [ ] Un libro inexistente responde 404 con sobre de error → HTTP 404
- [ ] Los datos inválidos responden 422 con sobre de error → HTTP 422
- [ ] Un libro válido sigue respondiendo 201 → HTTP 201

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

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?

<<<<<<< HEAD
* [ x ] [x] Respuestas correctas: 200, 201, 404 y 422.
* [ x ] No existen errores HTTP 500 en los cuatro casos probados.
* [ x ] Respuestas JSON correctamente configuradas.
### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> La IA inicialmente no consideró que algunos campos podían faltar al registrar un libro. Esto provocaba un error 422. Lo corregí colocando valores predeterminados en precio y disponible para que el registro funcionara correctamente.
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
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion08.html

---
<<<<<<< HEAD
**Firma digital:** [Orlando Tec Ciau]
=======
**Firma digital:** [Usuario de GitHub]
>>>>>>> upstream/main
