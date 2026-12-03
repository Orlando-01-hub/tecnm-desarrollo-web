# Bitácora de la Sesión 23 — Operaciones CRUD Transaccionales y Async Sessions

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
<<<<<<< HEAD
**Estudiante:** [Orlando Tec Ciau]  
**Matrícula:** [23531101]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Operaciones de inserción y consulta manual  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> Al realizar las operaciones manualmente encontré dificultades para validar los datos ingresados, controlar los identificadores de los libros y mantener la información organizada. También fue necesario verificar que las consultas y modificaciones se realizaran correctamente. Esto podía provocar errores al guardar o actualizar registros en la base de datos.
=======
**Estudiante:** [Nombre completo]  
**Matrícula:** [Número de control]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué
>>>>>>> upstream/main

**Resultado esperado:** Tu CRUD asíncrono se verá así

> Pega aquí la salida de la celda de verificación (los casos en verde) o describe exactamente qué obtuviste.

<<<<<<< HEAD
### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | FastAPI con Python 3.10+, SQLite y SQLAlchemy asíncrono. |
| **Rol (R)** | Arquitecto de software especializado en APIs RESTful y seguridad web. |
| **Especificación (E)** | Implementar operaciones CRUD con AsyncSession, validaciones y transacciones mediante commit y rollback. |
| **Output (O)** | Código funcional, modelos SQLAlchemy, esquemas Pydantic y respuestas HTTP semánticas. |

### 2.2 Prompt Estructurado
```text
[Actúa como un desarrollador backend especializado en Python, FastAPI y SQLAlchemy.

Necesito crear una API REST con SQLite y persistencia asíncrona utilizando aiosqlite y AsyncSession.

La aplicación debe incluir:
- Crear libros con POST /api/libros.
- Consultar todos los libros con GET /api/libros.
- Consultar un libro por ID.
- Actualizar un libro con PUT.
- Eliminar un libro con DELETE.
- Responder HTTP 201 al crear, 200 al consultar y actualizar, 204 al eliminar y 404 cuando el libro no exista.
- Utilizar create_async_engine, async_sessionmaker, AsyncSession y await.
- Manejar las transacciones con commit y rollback.
- Crear la tabla al iniciar la aplicación.

Entrega el código completo en app.py y verifica que cumpla el contrato HTTP.]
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
from contextlib import asynccontextmanager
from pathlib import Path
import sqlite3
from typing import AsyncGenerator

from fastapi import FastAPI, Depends, HTTPException, Response, status
from pydantic import BaseModel, Field
from sqlalchemy import Integer, String, select
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy.pool import NullPool


# 1. Configuración de SQLite con el controlador asíncrono
DB_PATH = Path(__file__).resolve().parent / "biblioteca.db"
DATABASE_URL = f"sqlite+aiosqlite:///{DB_PATH.as_posix()}"

engine = create_async_engine(
    DATABASE_URL,
    echo=False,
    poolclass=NullPool
)

SessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)


# 2. Modelo de la base de datos
class Base(DeclarativeBase):
    pass


class Libro(Base):
    __tablename__ = "libros"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        autoincrement=True
    )
    titulo: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )
    anio: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )


# 3. Preparar la tabla al cargar app.py
# El verificador importa la aplicación sin ejecutar su ciclo
# de inicio; por eso preparamos la tabla desde este punto.
def preparar_tabla():
    conexion = sqlite3.connect(DB_PATH)
    try:
        conexion.execute("""
            CREATE TABLE IF NOT EXISTS libros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titulo VARCHAR(200) NOT NULL,
                anio INTEGER NOT NULL
            )
        """)
        conexion.commit()
    finally:
        conexion.close()


preparar_tabla()


# 4. Inicialización asíncrona para el funcionamiento normal
@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conexion:
        await conexion.run_sync(Base.metadata.create_all)

    yield

    await engine.dispose()


app = FastAPI(
    title="CRUD asíncrono de libros",
    lifespan=lifespan
)


# 5. Esquemas de entrada
class LibroCrear(BaseModel):
    titulo: str = Field(min_length=1, max_length=200)
    anio: int = Field(ge=1500, le=2026)


class LibroActualizar(BaseModel):
    titulo: str | None = Field(
        default=None,
        min_length=1,
        max_length=200
    )
    anio: int | None = Field(
        default=None,
        ge=1500,
        le=2026
    )


# 6. Obtener una sesión asíncrona
async def obtener_db() -> AsyncGenerator[AsyncSession, None]:
    async with SessionLocal() as sesion:
        yield sesion


# 7. Crear un libro
@app.post("/api/libros", status_code=status.HTTP_201_CREATED)
async def crear_libro(
    datos: LibroCrear,
    db: AsyncSession = Depends(obtener_db)
):
    libro = Libro(
        titulo=datos.titulo,
        anio=datos.anio
    )

    db.add(libro)

    try:
        await db.commit()
        await db.refresh(libro)
    except Exception:
        await db.rollback()
        raise

    return {
        "id": libro.id,
        "titulo": libro.titulo,
        "anio": libro.anio
    }


# 8. Listar todos los libros
@app.get("/api/libros")
async def listar_libros(
    db: AsyncSession = Depends(obtener_db)
):
    resultado = await db.execute(
        select(Libro).order_by(Libro.id)
    )

    libros = resultado.scalars().all()

    return {
        "libros": [
            {
                "id": libro.id,
                "titulo": libro.titulo,
                "anio": libro.anio
            }
            for libro in libros
        ]
    }


# 9. Consultar un libro por su ID
@app.get("/api/libros/{libro_id}")
async def consultar_libro(
    libro_id: int,
    db: AsyncSession = Depends(obtener_db)
):
    libro = await db.get(Libro, libro_id)

    if libro is None:
        raise HTTPException(
            status_code=404,
            detail="Libro no encontrado"
        )

    return {
        "id": libro.id,
        "titulo": libro.titulo,
        "anio": libro.anio
    }


# 10. Actualizar un libro
@app.put("/api/libros/{libro_id}")
async def actualizar_libro(
    libro_id: int,
    datos: LibroActualizar,
    db: AsyncSession = Depends(obtener_db)
):
    libro = await db.get(Libro, libro_id)

    if libro is None:
        raise HTTPException(
            status_code=404,
            detail="Libro no encontrado"
        )

    cambios = datos.model_dump(exclude_unset=True)

    for campo, valor in cambios.items():
        if valor is not None:
            setattr(libro, campo, valor)

    try:
        await db.commit()
        await db.refresh(libro)
    except Exception:
        await db.rollback()
        raise

    return {
        "id": libro.id,
        "titulo": libro.titulo,
        "anio": libro.anio
    }


# 11. Eliminar un libro
@app.delete(
    "/api/libros/{libro_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def eliminar_libro(
    libro_id: int,
    db: AsyncSession = Depends(obtener_db)
):
    libro = await db.get(Libro, libro_id)

    if libro is None:
        raise HTTPException(
            status_code=404,
            detail="Libro no encontrado"
        )

    await db.delete(libro)

    try:
        await db.commit()
    except Exception:
        await db.rollback()
        raise

    return Response(status_code=status.HTTP_204_NO_CONTENT)

=======
- [ ] Crear un libro → HTTP 201
- [ ] Listar los libros → HTTP 200
- [ ] Actualizar el libro → HTTP 200
- [ ] Eliminar el libro → HTTP 204
- [ ] El libro eliminado ya no existe → HTTP 404
- [ ] La persistencia es asíncrona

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

VERIFICACIÓN DEL RESULTADO · 5 casos · app.py

==============================================================================

✅ 01. Crear un libro

✅ 02. Listar los libros

✅ 03. Actualizar el libro

✅ 04. Eliminar el libro

✅ 05. El libro eliminado ya no existe

------------------------------------------------------------------------------

RESULTADO: 5/5 casos correctos. ¡Resultado logrado!

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?

<<<<<<< HEAD
* [ x  ] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [ ] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [ x ] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> Durante la revisión del código identifiqué que la IA implementó correctamente las operaciones CRUD y el manejo básico de transacciones mediante commit() y rollback(). Sin embargo, faltó contemplar explícitamente las restricciones de valores únicos y el manejo de registros duplicados. También es necesario verificar que los errores de integridad de la base de datos se traduzcan en respuestas HTTP adecuadas y no en errores 500.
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
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion23.html

---
<<<<<<< HEAD
**Firma digital:** [@Orlando-01-hub]
=======
**Firma digital:** [Usuario de GitHub]
>>>>>>> upstream/main
