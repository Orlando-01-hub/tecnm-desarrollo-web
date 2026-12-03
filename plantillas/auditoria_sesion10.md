# Bitácora de la Sesión 10 — Hito 1: Mock API RESTful con OpenAPI y Validation Harness

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
<<<<<<< HEAD
**Estudiante:** [Orlando Tec Ciau]  
**Matrícula:** [23531101]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Integración de Router y esquemas de validación  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La mayor dificultad fue asegurar que cada ruta respondiera correctamente según lo que pedía el contrato. Al principio me enfoqué en que las operaciones funcionaran, pero después comprendí que también era importante devolver los códigos de respuesta adecuados en cada situación. Además, tuve que configurar correctamente las validaciones para evitar que se aceptaran datos incompletos o incorrectos.
=======
**Estudiante:** [Nombre completo]  
**Matrícula:** [Número de control]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué
>>>>>>> upstream/main

**Resultado esperado:** Tu Mock API del Hito 1 se comportará así

> Pega aquí la salida de la celda de verificación (los casos en verde) o describe exactamente qué obtuviste.

<<<<<<< HEAD
### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | FastAPI y Pydantic ejecutados en Google Colab, con validación de datos y documentación OpenAPI automática. |
| **Rol (R)** | Desarrollador backend responsable de crear una API RESTful para administrar libros. |
| **Especificación (E)** | CRUD completo sobre /api/libros, generación automática de IDs, validación de título y año, respuestas HTTP 200, 201, 204, 404, 405 y 422, y documentación disponible en /openapi.json. |
| **Output (O)** | Archivo app.py funcional que cumple el contrato del laboratorio y obtiene 9/9 casos correctos en la verificación. |

### 2.2 Prompt Estructurado
```text
[[Actúa como desarrollador backend especializado en FastAPI. Implementa una Mock API RESTful para la gestión de libros mediante un archivo app.py, incluyendo CRUD completo sobre /api/libros, generación automática de identificadores, validación de título y año con Pydantic, respuestas HTTP correctas (200, 201, 204, 404, 405 y 422), manejo de errores semánticos, documentación OpenAPI disponible en /openapi.json y cumplimiento de todos los casos de la suite de verificación del Hito 1.]]
=======
```text
[Pega aquí la salida de la verificación]
>>>>>>> upstream/main
```

## 2. Criterios de aceptación

<<<<<<< HEAD
## 3. Código Devuelto por el Modelo
```python
# %%writefile app.py
from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, Field

app = FastAPI(
    title="Mock API de Libros",
    version="0.1.0"
    )

# Implementa aquí el contrato declarado en el reto.
# Tú decides los modelos, las rutas, las validaciones y el manejo de errores.

# Modelo documentado en OpenAPI
class Libro(BaseModel):
    id: int
    titulo: str = Field(min_length=1, max_length=200)
    anio: int = Field(ge=1500, le=2026)

# Modelo para entrada de datos
class LibroEntrada(BaseModel):
    titulo: str = Field(min_length=1, max_length=200)
    anio: int = Field(ge=1500, le=2026)

libros = {}
siguiente_id = 1


@app.get("/api/libros")
def listar_libros():
    return {"libros": list(libros.values())}


@app.post(
    "/api/libros",
    response_model=Libro,
    status_code=201
)
def crear_libro(datos: LibroEntrada):
    global siguiente_id

    libro = {
        "id": siguiente_id,
        "titulo": datos.titulo,
        "anio": datos.anio
    }

    libros[siguiente_id] = libro
    siguiente_id += 1

    return libro


@app.get(
    "/api/libros/{libro_id}",
    response_model=Libro
)
def consultar_libro(libro_id: int):
    if libro_id not in libros:
        raise HTTPException(
            status_code=404,
            detail="Libro no encontrado"
        )

    return libros[libro_id]


@app.put(
    "/api/libros/{libro_id}",
    response_model=Libro
)
def actualizar_libro(libro_id: int, datos: LibroEntrada):
    if libro_id not in libros:
        raise HTTPException(
            status_code=404,
            detail="Libro no encontrado"
        )

    libro = {
        "id": libro_id,
        "titulo": datos.titulo,
        "anio": datos.anio
    }

    libros[libro_id] = libro

    return libro


@app.delete(
    "/api/libros/{libro_id}",
    status_code=204
)
def eliminar_libro(libro_id: int):
    if libro_id not in libros:
        raise HTTPException(
            status_code=404,
            detail="Libro no encontrado"
        )

    del libros[libro_id]

    return Response(status_code=204)
=======
- [ ] Listado inicial vacío → HTTP 200
- [ ] Creación válida → HTTP 201
- [ ] Consulta del libro creado → HTTP 200
- [ ] Actualización del libro → HTTP 200
- [ ] Eliminación del libro → HTTP 204
- [ ] El libro eliminado ya no existe → HTTP 404
- [ ] Validación de datos inválidos → HTTP 422
- [ ] Método no permitido → HTTP 405
- [ ] Contrato OpenAPI disponible → HTTP 200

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
* [ x ] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [ x ] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [ x ] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> La verificación me ayudó a identificar detalles que inicialmente no había considerado, como la importancia de que cada respuesta utilizara el código HTTP correcto. Al revisar los resultados pude confirmar que la validación de datos, el manejo de errores y la documentación de la API cumplían con los requisitos establecidos en el reto.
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
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion10.html

---
<<<<<<< HEAD
**Firma digital:** [Orlando Tec Ciau]
=======
**Firma digital:** [Usuario de GitHub]
>>>>>>> upstream/main
