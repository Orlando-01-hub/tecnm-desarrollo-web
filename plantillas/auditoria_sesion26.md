# Bitácora de la Sesión 26 — Transacciones ACID, Aislamiento y Rollback

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
<<<<<<< HEAD
**Estudiante:** [Orlando Tec Ciau]  
**Matrícula:** [23531101]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Bloque try/except con rollback() explicito  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La principal dificultad fue controlar que las dos operaciones del préstamo se realizaran correctamente: descontar un ejemplar del libro y registrar el préstamo. Si la segunda operación fallaba, podía quedar información inconsistente. Para evitarlo, fue necesario utilizar un bloque try/except con COMMIT cuando todo se completaba correctamente y ROLLBACK cuando ocurría un error.
=======
**Estudiante:** [Nombre completo]  
**Matrícula:** [Número de control]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué
>>>>>>> upstream/main

**Resultado esperado:** Tu préstamo transaccional se verá así

> Pega aquí la salida de la celda de verificación (los casos en verde) o describe exactamente qué obtuviste.

<<<<<<< HEAD
### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Python 3, FastAPI, SQLAlchemy asíncrono y SQLite con aiosqlite en Google Colab. |
| **Rol (R)** | Desarrollador backend especializado en APIs REST y transacciones de bases de datos. |
| **Especificación (E)** | Crear endpoints GET /api/libros/{id} y POST /api/prestamos. Descontar un ejemplar y registrar el préstamo en una sola transacción. Responder 409 cuando no exista stock y evitar inventarios negativos. |
| **Output (O)** | Archivo app.py funcional, respuestas JSON y pruebas HTTP aprobadas por el verificador. |

### 2.2 Prompt Estructurado
```text
[Actúa como arquitecto de software especializado en Python y FastAPI. Desarrolla una API para administrar préstamos de libros utilizando SQLite y transacciones ACID.

La API debe cumplir los siguientes requisitos:

Consultar los ejemplares disponibles de un libro mediante GET /api/libros/{id}.
Registrar un préstamo mediante POST /api/prestamos.
Descontar un ejemplar y registrar el préstamo dentro de una misma transacción.
Utilizar COMMIT cuando las operaciones terminen correctamente y ROLLBACK cuando ocurra un error.
Evitar que el inventario quede con cantidades negativas.
Si no existen ejemplares disponibles, responder con HTTP 409 y el mensaje {"error":"sin ejemplares"}.
Utilizar códigos HTTP adecuados y respuestas JSON.
Cerrar correctamente las conexiones a la base de datos.

Entrega el código completo app.py, con manejo de errores y transacciones seguras.]
=======
```text
[Pega aquí la salida de la verificación]
>>>>>>> upstream/main
```

## 2. Criterios de aceptación

<<<<<<< HEAD
## 3. Código Devuelto por el Modelo
```
%%writefile app.py

from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

import sqlite3

# ==========================================
# 1. CONFIGURACIÓN
# ==========================================

app = FastAPI(
    title="Biblioteca - Transacciones ACID"
)

DATABASE = "biblioteca.db"


# ==========================================
# 2. CONEXIÓN A LA BASE DE DATOS
# ==========================================

def conectar():

    conn = sqlite3.connect(
        DATABASE,
        timeout=10
    )

    conn.row_factory = sqlite3.Row

    return conn


# ==========================================
# 3. INICIALIZAR BASE DE DATOS
# ==========================================

def inicializar_bd():

    conn = conectar()

    try:

        conn.execute("""
            CREATE TABLE IF NOT EXISTS libros (
                id INTEGER PRIMARY KEY,
                titulo TEXT NOT NULL,
                ejemplares INTEGER NOT NULL
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS prestamos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                libro_id INTEGER NOT NULL,
                usuario TEXT NOT NULL
            )
        """)

        conn.execute("""
            INSERT OR IGNORE INTO libros
            (id, titulo, ejemplares)
            VALUES (1, 'Rayuela', 1)
        """)

        conn.commit()

    finally:

        conn.close()


# ==========================================
# 4. MODELO DE ENTRADA
# ==========================================

class PrestamoRequest(BaseModel):

    libro_id: int

    usuario: str = Field(
        min_length=1,
        max_length=100
    )


# ==========================================
# 5. INICIO DE LA API
# ==========================================

@app.get("/")
def inicio():

    inicializar_bd()

    return {
        "mensaje": "API de biblioteca funcionando"
    }


# ==========================================
# 6. CONSULTAR LIBRO
# ==========================================

@app.get("/api/libros/{libro_id}")
def consultar_libro(libro_id: int):

    inicializar_bd()

    conn = conectar()

    try:

        libro = conn.execute(
            """
            SELECT id, ejemplares
            FROM libros
            WHERE id = ?
            """,
            (libro_id,)
        ).fetchone()

        if libro is None:

            raise HTTPException(
                status_code=404,
                detail="Libro no encontrado"
            )

        return {
            "id": libro["id"],
            "ejemplares": libro["ejemplares"]
        }

    finally:

        conn.close()


# ==========================================
# 7. REGISTRAR PRÉSTAMO
# ==========================================

@app.post(
    "/api/prestamos",
    status_code=201
)
def crear_prestamo(datos: PrestamoRequest):

    inicializar_bd()

    conn = conectar()

    try:

        # INICIAR TRANSACCIÓN
        conn.execute("BEGIN IMMEDIATE")

        # Buscar libro
        libro = conn.execute(
            """
            SELECT id, ejemplares
            FROM libros
            WHERE id = ?
            """,
            (datos.libro_id,)
        ).fetchone()

        # Validar existencia
        if libro is None:

            conn.rollback()

            raise HTTPException(
                status_code=404,
                detail="Libro no encontrado"
            )

        # Validar disponibilidad
        if libro["ejemplares"] <= 0:

            conn.rollback()

            return JSONResponse(
                status_code=409,
                content={
                    "error": "sin ejemplares"
                }
            )

        # DESCONTAR UN EJEMPLAR
        conn.execute(
            """
            UPDATE libros
            SET ejemplares = ejemplares - 1
            WHERE id = ?
            """,
            (datos.libro_id,)
        )

        # REGISTRAR EL PRÉSTAMO
        cursor = conn.execute(
            """
            INSERT INTO prestamos
            (libro_id, usuario)
            VALUES (?, ?)
            """,
            (
                datos.libro_id,
                datos.usuario
            )
        )

        prestamo_id = cursor.lastrowid

        # CONSULTAR STOCK ACTUALIZADO
        resultado = conn.execute(
            """
            SELECT ejemplares
            FROM libros
            WHERE id = ?
            """,
            (datos.libro_id,)
        ).fetchone()

        # RESPUESTA JSON
        respuesta = {
            "prestamo_id": prestamo_id,
            "libro_id": datos.libro_id,
            "quedan": resultado["ejemplares"]
        }

        # CONFIRMAR TRANSACCIÓN
        conn.commit()

        return respuesta

    except HTTPException:

        conn.rollback()

        raise

    except Exception:

        # DESHACER CAMBIOS SI OCURRE UN ERROR
        conn.rollback()

        raise HTTPException(
            status_code=500,
            detail="Error al procesar el préstamo"
        )

    finally:

        # CERRAR CONEXIÓN
        conn.close()

=======
- [ ] El libro inicia con un ejemplar → HTTP 200
- [ ] El primer préstamo se completa → HTTP 201
- [ ] El stock quedó en cero → HTTP 200
- [ ] El segundo préstamo falla con 409 → HTTP 409
- [ ] El stock no quedó negativo → HTTP 200
- [ ] La operación usa una transacción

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

<<<<<<< HEAD
## Evidencia Verificada

==============================================================================

VERIFICACIÓN DEL RESULTADO · 5 casos · app.py

==============================================================================

✅ 01. El libro inicia con un ejemplar

✅ 02. El primer préstamo se completa

✅ 03. El stock quedó en cero

✅ 04. El segundo préstamo falla con 409

✅ 05. El stock no quedó negativo

------------------------------------------------------------------------------

RESULTADO: 5/5 casos correctos. ¡Resultado logrado!

## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de aborto por falla intermedia y consistencia

* [ x ] Respuestas semánticas correctas para las pruebas realizadas.
* [ x ] No existen errores HTTP 500 durante las pruebas.
* [ x ] Encabezados Content-Type: application/json correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> Inicialmente, la IA omitió algunos campos necesarios en las respuestas JSON, como el id del libro y el libro_id del préstamo. Esto provocó que algunas pruebas del verificador fallaran. Corregí las respuestas agregando esos campos y reforcé el manejo de transacciones para que, si no existen ejemplares o ocurre un error, se ejecute ROLLBACK. Después de las correcciones, las cinco pruebas del Test Harness HTTP se completaron correctamente.
=======
- ¿Qué estructura elegiste y por qué?
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?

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
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion26.html

---
<<<<<<< HEAD
**Firma digital:** [@Orlando-01-hub]
=======
**Firma digital:** [Usuario de GitHub]
>>>>>>> upstream/main
