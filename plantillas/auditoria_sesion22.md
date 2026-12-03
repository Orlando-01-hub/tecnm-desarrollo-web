# Bitácora de la Sesión 22 — Modelado Relacional (1:1, 1:N, N:M) con ORMs

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
<<<<<<< HEAD
**Estudiante:** [Orlando Tec Ciau]  
**Matrícula:** [23531101]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Definición de tablas relacionales en código  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad fue relacionar correctamente los autores con sus libros, porque cada libro debía quedar asociado a un autor mediante una llave foránea. También fue necesario comprobar que el autor existiera antes de registrar un libro.
=======
**Estudiante:** [Nombre completo]  
**Matrícula:** [Número de control]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué
>>>>>>> upstream/main

**Resultado esperado:** Tu relación autor → libros se verá así

> Pega aquí la salida de la celda de verificación (los casos en verde) o describe exactamente qué obtuviste.

<<<<<<< HEAD
### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Python 3, FastAPI y SQLAlchemy utilizando SQLite en Google Colab. |
| **Rol (R)** | Desarrollador backend especializado en APIs REST y modelado de bases de datos. |
| **Especificación (E)** | Crear los modelos Autor y Libro con una relación 1:N, utilizar llaves foráneas y desarrollar rutas para registrar y consultar autores y libros. |
| **Output (O)** | Código funcional en app.py, modelos ORM relacionados y respuestas HTTP en formato JSON. |

### 2.2 Prompt Estructurado
```text
[Actúa como un desarrollador backend especializado en Python,
FastAPI y SQLAlchemy.
Necesito crear una API REST que utilice SQLite y SQLAlchemy
para relacionar autores y libros mediante una relación 1:N.
La aplicación debe incluir:
- Un modelo Autor con id y nombre.
- Un modelo Libro con id, titulo, anio y autor_id.
- Una llave foránea que relacione libros con autores.
- Una relación relationship() entre ambos modelos.
- POST /api/autores para registrar autores.
- POST /api/autores/{id}/libros para registrar libros asociados.
- GET /api/autores/{id} para consultar un autor con sus libros.
- GET /api/libros para consultar todos los libros.
- Validar los datos recibidos.
- Responder con HTTP 201 al registrar y HTTP 200 al consultar.
- Devolver los resultados en formato JSON.
- Comprobar que el autor exista antes de registrar un libro.
Entrega el código completo en app.py, listo para ejecutarse
y verificarse en Google Colab.]
=======
```text
[Pega aquí la salida de la verificación]
>>>>>>> upstream/main
```

## 2. Criterios de aceptación

- [ ] Se crea el autor → HTTP 201
- [ ] Se crea el libro asociado → HTTP 201
- [ ] El autor devuelve sus libros → HTTP 200
- [ ] El listado de libros funciona → HTTP 200
- [ ] La relación ORM está declarada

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
from fastapi import FastAPI, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship, sessionmaker, Session

# Configuración de la base de datos
DATABASE_URL = "sqlite:///./biblioteca.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

app = FastAPI(title="Relación entre autores y libros")


# Modelo Autor
class Autor(Base):
    __tablename__ = "autores"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String, nullable=False)

    libros = relationship(
        "Libro",
        back_populates="autor",
        cascade="all, delete-orphan"
    )


# Modelo Libro
class Libro(Base):
    __tablename__ = "libros"

    id = Column(Integer, primary_key=True, index=True)
    titulo = Column(String, nullable=False)
    anio = Column(Integer, nullable=False)
    autor_id = Column(Integer, ForeignKey("autores.id"), nullable=False)

    autor = relationship("Autor", back_populates="libros")


# Crear las tablas automáticamente
Base.metadata.create_all(bind=engine)


# Esquemas de entrada
class AutorEntrada(BaseModel):
    nombre: str = Field(min_length=1, max_length=200)


class LibroEntrada(BaseModel):
    titulo: str = Field(min_length=1, max_length=200)
    anio: int = Field(ge=1500, le=2026)


# Conexión a la base de datos
def obtener_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Registrar un autor
@app.post("/api/autores", status_code=201)
def crear_autor(
    datos: AutorEntrada,
    db: Session = Depends(obtener_db)
):
    autor = Autor(nombre=datos.nombre)
    db.add(autor)
    db.commit()
    db.refresh(autor)

    return {
        "id": autor.id,
        "nombre": autor.nombre
    }


# Registrar un libro asociado a un autor
@app.post("/api/autores/{autor_id}/libros", status_code=201)
def crear_libro(
    autor_id: int,
    datos: LibroEntrada,
    db: Session = Depends(obtener_db)
):
    autor = db.query(Autor).filter(Autor.id == autor_id).first()

    if autor is None:
        raise HTTPException(
            status_code=404,
            detail="Autor no encontrado"
        )

    libro = Libro(
        titulo=datos.titulo,
        anio=datos.anio,
        autor=autor
    )

    db.add(libro)
    db.commit()
    db.refresh(libro)

    return {
        "id": libro.id,
        "titulo": libro.titulo,
        "anio": libro.anio,
        "autor_id": libro.autor_id
    }


# Consultar un autor con sus libros
@app.get("/api/autores/{autor_id}")
def consultar_autor(
    autor_id: int,
    db: Session = Depends(obtener_db)
):
    autor = db.query(Autor).filter(Autor.id == autor_id).first()

    if autor is None:
        raise HTTPException(
            status_code=404,
            detail="Autor no encontrado"
        )

    return {
        "id": autor.id,
        "nombre": autor.nombre,
        "libros": [
            {
                "id": libro.id,
                "titulo": libro.titulo
            }
            for libro in autor.libros
        ]
    }


# Consultar todos los libros
@app.get("/api/libros")
def listar_libros(db: Session = Depends(obtener_db)):
    libros = db.query(Libro).order_by(Libro.id).all()

    return {
        "libros": [
            {
                "id": libro.id,
                "titulo": libro.titulo,
                "anio": libro.anio,
                "autor_id": libro.autor_id
            }
            for libro in libros
        ]
    }


<<<<<<< HEAD
---
## Evidencia Verificada

==============================================================================

VERIFICACIÓN DEL RESULTADO · 4 casos · app.py

==============================================================================

✅ 01. Se crea el autor

✅ 02. Se crea el libro asociado

✅ 03. El autor devuelve sus libros

✅ 04. El listado de libros funciona

------------------------------------------------------------------------------

RESULTADO: 4/4 casos correctos. ¡Resultado logrado!
=======
## 4. Decisiones de diseño
>>>>>>> upstream/main

- ¿Qué estructura elegiste y por qué?
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?

<<<<<<< HEAD
* [ ] Respuestas semánticas correctas (`200 OK`, `201 Created`, `400 Bad Request`, `422 Unprocessable`).
* [ ] No existen respuestas HTTP `500 Internal Server Error` no capturadas.
* [ ] Encabezados `Content-Type: application/json` correctamente configurados.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> Un caso importante fue evitar que se registraran libros con un autor que no existe. Para solucionarlo, agregué una comprobación del autor antes de guardar el libro. Cuando no se encuentra, la API responde con un error HTTP 404 en lugar de intentar registrar información incorrecta.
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
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion22.html

---
<<<<<<< HEAD
**Firma digital:** [@Orlando-01-hub]
=======
**Firma digital:** [Usuario de GitHub]
>>>>>>> upstream/main
