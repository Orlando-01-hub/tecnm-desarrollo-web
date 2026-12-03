# Bitácora de la Sesión 21 — Fundamentos de Persistencia: SQLite / PostgreSQL y Drivers

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
<<<<<<< HEAD
**Estudiante:** [Orlando Tec Ciau]  
**Matrícula:** [23531101]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Conexión manual y ejecución de sentencias SQL  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad fue conectar la aplicación con la base de datos SQLite y lograr que los libros se guardaran correctamente. También fue necesario validar los datos recibidos para evitar registros incorrectos y asegurar que la tabla se creara automáticamente.
=======
**Estudiante:** [Nombre completo]  
**Matrícula:** [Número de control]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué
>>>>>>> upstream/main

**Resultado esperado:** Tus libros sobrevivirán al reinicio

> Pega aquí la salida de la celda de verificación (los casos en verde) o describe exactamente qué obtuviste.

<<<<<<< HEAD
### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Python 3 y FastAPI utilizando SQLite en Google Colab. |
| **Rol (R)** | Desarrollador backend especializado en APIs REST y persistencia de datos. |
| **Especificación (E)** | Crear una tabla llamada libros, utilizar consultas SQL parametrizadas y desarrollar las rutas GET y POST para consultar y registrar libros. |
| **Output (O)** | Código funcional en app.py, validación con Pydantic y respuestas HTTP correctas. |

### 2.2 Prompt Estructurado
```text
[Actúa como un desarrollador backend especializado en Python y FastAPI.
Necesito crear una API REST que utilice SQLite para almacenar información de libros.
La aplicación debe crear automáticamente una base de datos llamada biblioteca.db y una tabla libros con los campos id, titulo y anio.
Debe incluir:
- POST /api/libros para registrar libros.
- GET /api/libros para consultar todos los libros.
- Validar que el título tenga entre 1 y 200 caracteres.
- Validar que el año esté entre 1500 y 2026.
- Utilizar consultas SQL parametrizadas.
- Responder con HTTP 201 al registrar un libro y HTTP 200 al consultar.
- Devolver los datos en formato JSON.

Entrega el código completo y organizado en app.py, listo para ejecutarse y verificarse.]
=======
```text
[Pega aquí la salida de la verificación]
>>>>>>> upstream/main
```

## 2. Criterios de aceptación

<<<<<<< HEAD
## 3. Código Devuelto por el Modelo
```python
# from fastapi import FastAPI
from pydantic import BaseModel, Field
import sqlite3

app = FastAPI(title="Tus libros sobrevivirán al reinicio")
DB = "biblioteca.db"

def iniciar_bd():
    conexion = sqlite3.connect(DB)
    conexion.execute("""
        CREATE TABLE IF NOT EXISTS libros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            anio INTEGER NOT NULL
        )
    """)
    conexion.commit()
    conexion.close()

iniciar_bd()

class Libro(BaseModel):
    titulo: str = Field(min_length=1, max_length=200)
    anio: int = Field(ge=1500, le=2026)

@app.post("/api/libros", status_code=201)
def crear_libro(libro: Libro):
    conexion = sqlite3.connect(DB)
    cursor = conexion.execute(
        "INSERT INTO libros (titulo, anio) VALUES (?, ?)",
        (libro.titulo, libro.anio)
    )
    conexion.commit()
    nuevo_id = cursor.lastrowid
    conexion.close()
    return {
        "id": nuevo_id,
        "titulo": libro.titulo,
        "anio": libro.anio
    }

@app.get("/api/libros")
def listar_libros():
    conexion = sqlite3.connect(DB)
    conexion.row_factory = sqlite3.Row
    filas = conexion.execute(
        "SELECT id, titulo, anio FROM libros ORDER BY id"
    ).fetchall()
    conexion.close()
    return {"libros": [dict(fila) for fila in filas]}
=======
- [ ] La base inicia sin libros → HTTP 200
- [ ] El libro se inserta en SQLite → HTTP 201
- [ ] El listado lee la base → HTTP 200
- [ ] La fila existe en el archivo SQLite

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

✅ 01. La base inicia sin libros

✅ 02. El libro se inserta en SQLite

✅ 03. El listado lee la base

------------------------------------------------------------------------------

RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?

<<<<<<< HEAD
* [ x ] Respuestas semánticas correctas en las operaciones probadas (200 OK y 201 Created).
* [ x ] Las pruebas de registro y consulta se realizaron correctamente, sin respuestas HTTP 500.
* [ x ] Las respuestas de la API se entregaron en formato JSON.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> Al principio, la base de datos podía no estar inicializada cuando se realizaba la primera consulta. Se corrigió creando automáticamente la tabla libros al cargar el archivo app.py. También se utilizaron consultas SQL parametrizadas para evitar insertar los datos directamente en las instrucciones SQL.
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
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion21.html

---
<<<<<<< HEAD
**Firma digital:** [@Orlando-01-hub]
=======
**Firma digital:** [Usuario de GitHub]
>>>>>>> upstream/main
