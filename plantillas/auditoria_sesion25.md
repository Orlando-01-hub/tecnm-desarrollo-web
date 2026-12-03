# Bitácora de la Sesión 25 — Consultas Complejas, Joins y Carga Ansiosa (Eager Loading)

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
<<<<<<< HEAD
**Estudiante:** [Orlando Tec Ciau]  
**Matrícula:** [23531101]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Consulta SQL con INNER JOIN manual  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad que encontré fue relacionar correctamente las tablas de autores y libros para mostrar los libros dentro de cada autor. También me costó evitar que se realizaran demasiadas consultas a la base de datos. Para solucionarlo utilicé SQLAlchemy con la carga ansiosa mediante selectinload().
=======
**Estudiante:** [Nombre completo]  
**Matrícula:** [Número de control]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué
>>>>>>> upstream/main

**Resultado esperado:** Tu consulta ansiosa se verá así

> Pega aquí la salida de la celda de verificación (los casos en verde) o describe exactamente qué obtuviste.

<<<<<<< HEAD
### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Python 3, FastAPI, SQLAlchemy y SQLite trabajando en Google Colab. |
| **Rol (R)** | Desarrollador especializado en APIs REST, consultas ORM y relaciones entre tablas. |
| **Especificación (E)** | Crear los modelos Autor y Libro, relacionarlos mediante una llave foránea e implementar las rutas GET /api/autores, GET /api/autores/{id} y GET /api/libros. Utilizar selectinload() para evitar el problema N+1. |
| **Output (O)** | Archivo app.py funcional, con respuestas JSON que incluyan los libros relacionados con cada autor y códigos HTTP adecuados. |

### 2.2 Prompt Estructurado
```text
[Actúa como un desarrollador experto en Python, FastAPI y SQLAlchemy.
Necesito crear una API para consultar autores y sus libros.
Requisitos:

1. Crear los modelos Autor y Libro.
2. Relacionar los modelos mediante una llave foránea.
3. Registrar exactamente estos datos:
   - Gabriel García Márquez → Cien años de soledad.
   - Julio Cortázar → Rayuela.
4. Crear GET /api/autores para mostrar todos los autores con sus libros.
5. Crear GET /api/autores/{id} para consultar un autor específico con sus libros.
6. Mantener disponible GET /api/libros.
7. Utilizar selectinload() o joinedload() para evitar el problema N+1.
8. Devolver respuestas JSON y utilizar HTTP 404 cuando no exista el autor.

Entrega el código completo en app.py, organizado y explicado
de forma sencilla para poder ejecutarlo en Google Colab.]
=======
```text
[Pega aquí la salida de la verificación]
>>>>>>> upstream/main
```

## 2. Criterios de aceptación

- [ ] Los autores llegan con sus libros → HTTP 200
- [ ] Un autor concreto trae sus libros → HTTP 200
- [ ] El listado de libros sigue disponible → HTTP 200
- [ ] Se usa carga ansiosa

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
```
%%writefile app.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict
from sqlalchemy import create_engine, ForeignKey, String, Integer, select
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
    sessionmaker,
    selectinload
)

# --------------------------------
# 1. Configuración de la base datos
# --------------------------------

DATABASE_URL = "sqlite:///biblioteca_s25.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(bind=engine)


# --------------------------------
# 2. Modelos de SQLAlchemy
# --------------------------------

class Base(DeclarativeBase):
    pass


class Autor(Base):
    __tablename__ = "autores"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nombre: Mapped[str] = mapped_column(String(120), nullable=False)

    libros: Mapped[list["Libro"]] = relationship(
        back_populates="autor"
    )


class Libro(Base):
    __tablename__ = "libros"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    titulo: Mapped[str] = mapped_column(String(150), nullable=False)
    autor_id: Mapped[int] = mapped_column(ForeignKey("autores.id"))

    autor: Mapped["Autor"] = relationship(
        back_populates="libros"
    )


# --------------------------------
# 3. Esquemas de respuesta
# --------------------------------

class LibroRespuesta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    titulo: str


class AutorRespuesta(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nombre: str
    libros: list[LibroRespuesta]


class ListaAutores(BaseModel):
    autores: list[AutorRespuesta]


class ListaLibros(BaseModel):
    libros: list[LibroRespuesta]


# --------------------------------
# 4. Crear tablas y sembrar datos
# --------------------------------

Base.metadata.create_all(bind=engine)

with SessionLocal() as db:
    if db.query(Autor).count() == 0:
        autor1 = Autor(nombre="Gabriel García Márquez")
        autor1.libros.append(
            Libro(titulo="Cien años de soledad")
        )

        autor2 = Autor(nombre="Julio Cortázar")
        autor2.libros.append(
            Libro(titulo="Rayuela")
        )

        db.add_all([autor1, autor2])
        db.commit()


# --------------------------------
# 5. Crear la aplicación FastAPI
# --------------------------------

app = FastAPI(title="API de autores y libros")


# --------------------------------
# 6. Listar autores con sus libros
# --------------------------------

@app.get("/api/autores", response_model=ListaAutores)
def listar_autores():
    with SessionLocal() as db:
        consulta = (
            select(Autor)
            .options(selectinload(Autor.libros))
        )

        autores = db.scalars(consulta).all()

        return {"autores": autores}


# --------------------------------
# 7. Consultar un autor por ID
# --------------------------------

@app.get("/api/autores/{id}", response_model=AutorRespuesta)
def obtener_autor(id: int):
    with SessionLocal() as db:
        consulta = (
            select(Autor)
            .where(Autor.id == id)
            .options(selectinload(Autor.libros))
        )

        autor = db.scalars(consulta).first()

        if autor is None:
            raise HTTPException(
                status_code=404,
                detail="Autor no encontrado"
            )

        return autor


# --------------------------------
# 8. Listar libros
# --------------------------------

@app.get("/api/libros", response_model=ListaLibros)
def listar_libros():
    with SessionLocal() as db:
        libros = db.scalars(select(Libro)).all()

        return {"libros": libros}


## 4. Decisiones de diseño

<<<<<<< HEAD
## Evidencia Verificada

==============================================================================

VERIFICACIÓN DEL RESULTADO · 3 casos · app.py

==============================================================================

✅ 01. Los autores llegan con sus libros

✅ 02. Un autor concreto trae sus libros

✅ 03. El listado de libros sigue disponible

------------------------------------------------------------------------------

RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Prevención del problema N+1 de consultas en bucle
* [ x ] Se verificaron las respuestas HTTP 200 OK en las rutas de autores y libros.
* [ x ] No existen respuestas HTTP 500 Internal Server Error no capturadas.
* [ x ] Las respuestas incluyen el encabezado Content-Type: application/json.

   Se comprobaron las rutas GET /api/autores, GET /api/autores/1 y GET /api/libros. Se esperaba recibir el código 200 OK y los datos en formato JSON, incluyendo los libros relacionados con cada autor.


### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> La solución necesitaba contemplar el caso de buscar un autor que no existe. Para corregirlo agregué una validación que devuelve el código HTTP 404 Not Found cuando no se encuentra el autor. También revisé que las rutas devolvieran los datos en formato JSON y utilizaran selectinload() para evitar el problema N+1.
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
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion25.html

---
<<<<<<< HEAD
**Firma digital:** [@Orlando-01-hub]
=======
**Firma digital:** [Usuario de GitHub]
>>>>>>> upstream/main
