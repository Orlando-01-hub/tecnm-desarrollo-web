# Bitácora de la Sesión 27 — Blindaje OWASP: Prevención Total de SQL Injection (SQLi)

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
<<<<<<< HEAD
**Estudiante:** [Orlando Tec Ciau]  
**Matrícula:** [23531101]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Demostración de vulnerabilidad SQLi en consulta cruda  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La principal dificultad fue comprender cómo una consulta SQL construida directamente con los datos recibidos por HTTP puede ser vulnerable a una inyección SQL. También resultó complicado validar manualmente las entradas y evitar que caracteres especiales modificaran la consulta original. Por eso es necesario utilizar consultas parametrizadas y validar los datos antes de procesarlos.
=======
**Estudiante:** [Nombre completo]  
**Matrícula:** [Número de control]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué
>>>>>>> upstream/main

**Resultado esperado:** Tu búsqueda segura se verá así

> Pega aquí la salida de la celda de verificación (los casos en verde) o describe exactamente qué obtuviste.

<<<<<<< HEAD
### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | FastAPI 0.110+ (Python 3.10+) o PHP 8.2 |
| **Rol (R)** | Arquitecto de software senior especialista en APIs RESTful y Seguridad Web |
| **Especificación (E)** | Consultas parametrizadas obligatorias y ORM seguro |
| **Output (O)** | Solo código modular, esquemas Pydantic/DTO y códigos HTTP semánticos |

### 2.2 Prompt Estructurado
```text
[Actúa como un arquitecto de software especializado en seguridad web y desarrollo de APIs REST con Python y FastAPI.

Desarrolla una API que implemente medidas de protección contra SQL Injection (SQLi).

Requisitos:
Utilizar consultas SQL parametrizadas.
Implementar SQLAlchemy ORM para interactuar con la base de datos.
Validar los datos recibidos mediante esquemas Pydantic.
Evitar la concatenación de datos del usuario dentro de las consultas SQL.
Implementar validaciones para las peticiones HTTP.
Manejar correctamente los errores y códigos de estado HTTP.
Devolver respuestas JSON.
Evitar errores internos no controlados.
Mantener una estructura de código clara, modular y segura.

Entrega el código completo y explica cómo las consultas parametrizadas ayudan a prevenir ataques de inyección SQL.]
=======
```text
[Pega aquí la salida de la verificación]
>>>>>>> upstream/main
```

## 2. Criterios de aceptación

<<<<<<< HEAD
## 3. Código Devuelto por el Modelo
```%%writefile app.py

from fastapi import FastAPI, HTTPException
import sqlite3

app = FastAPI(title="API de búsqueda segura contra SQL Injection")

DATABASE = "biblioteca.db"


# 1. Conexión a la base de datos
def conectar():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# 2. Crear tabla y registrar libros de prueba
def inicializar_bd():
    conn = conectar()

    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS libros (
                id INTEGER PRIMARY KEY,
                titulo TEXT NOT NULL
            )
        """)

        conn.execute("""
            INSERT OR IGNORE INTO libros (id, titulo)
            VALUES (1, 'Cien años de soledad')
        """)

        conn.execute("""
            INSERT OR IGNORE INTO libros (id, titulo)
            VALUES (2, 'Rayuela')
        """)

        conn.commit()

    finally:
        conn.close()


# 3. Página principal
@app.get("/")
def inicio():
    inicializar_bd()
    return {"mensaje": "API de biblioteca segura funcionando"}


# 4. Buscar libros de forma segura
@app.get("/api/libros/buscar")
def buscar_libros(titulo: str):
    inicializar_bd()

    conn = conectar()

    try:
        consulta = """
            SELECT id, titulo
            FROM libros
            WHERE titulo LIKE ?
            ORDER BY id
        """

        # El texto se envía como parámetro, no como código SQL.
        resultado = conn.execute(
            consulta,
            (f"%{titulo}%",)
        ).fetchall()

        libros = [
            {"id": libro["id"], "titulo": libro["titulo"]}
            for libro in resultado
        ]

        return {"libros": libros}

    finally:
        conn.close()


# 5. Consultar libro por ID
@app.get("/api/libros/{libro_id}")
def consultar_libro(libro_id: int):
    inicializar_bd()

    conn = conectar()

    try:
        libro = conn.execute(
            "SELECT id, titulo FROM libros WHERE id = ?",
            (libro_id,)
        ).fetchone()

        if libro is None:
            raise HTTPException(
                status_code=404,
                detail="Libro no encontrado"
            )

        return {
            "id": libro["id"],
            "titulo": libro["titulo"]
        }

    finally:
        conn.close()
=======
- [ ] Una búsqueda normal encuentra un libro → HTTP 200
- [ ] El payload de inyección no devuelve toda la tabla → HTTP 200
- [ ] El acceso por id sigue funcionando → HTTP 200
- [ ] La consulta usa parámetros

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

✅ 01. Una búsqueda normal encuentra un libro

✅ 02. El payload de inyección no devuelve toda la tabla

✅ 03. El acceso por id sigue funcionando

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
> Durante la auditoría identifiqué que era necesario reforzar la seguridad de las consultas SQL para evitar que los datos recibidos del usuario modificaran su estructura. Se corrigió utilizando consultas parametrizadas y validaciones de entrada. También se revisó el manejo de errores HTTP para responder correctamente ante datos inválidos e intentos de inyección SQL, evitando errores internos no controlados.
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
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion27.html

---
<<<<<<< HEAD
**Firma digital:** [@Orlando-01-hub]
=======
**Firma digital:** [Usuario de GitHub]
>>>>>>> upstream/main
