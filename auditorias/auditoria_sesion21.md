# Bitácora de Requerimientos y Auditoría IA — Sesión 21
**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Tema:** Fundamentos de Persistencia: SQLite / PostgreSQL y Drivers  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Orlando Tec Ciau]  
**Matrícula:** [23531101]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Conexión manual y ejecución de sentencias SQL  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad fue conectar la aplicación con la base de datos SQLite y lograr que los libros se guardaran correctamente. También fue necesario validar los datos recibidos para evitar registros incorrectos y asegurar que la tabla se creara automáticamente.

---

## 2. Fase 2: El Científico (Ingeniería de Requerimientos C-R-E-O)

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
```

---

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

---

## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de recuperación ante desconexión de DB

* [ x ] Respuestas semánticas correctas en las operaciones probadas (200 OK y 201 Created).
* [ x ] Las pruebas de registro y consulta se realizaron correctamente, sin respuestas HTTP 500.
* [ x ] Las respuestas de la API se entregaron en formato JSON.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> Al principio, la base de datos podía no estar inicializada cuando se realizaba la primera consulta. Se corrigió creando automáticamente la tabla libros al cargar el archivo app.py. También se utilizaron consultas SQL parametrizadas para evitar insertar los datos directamente en las instrucciones SQL.

---
**Firma digital:** [@Orlando-01-hub]
