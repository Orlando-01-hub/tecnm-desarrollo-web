# Bitácora de la Sesión 24 — Migraciones de Base de Datos con Alembic / Phinx

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
<<<<<<< HEAD
**Estudiante:** [Orlando Tec Ciau]  
**Matrícula:** [23531101]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Script SQL de actualización de esquema  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad que encontré fue crear y modificar manualmente la estructura de la base de datos sin cometer errores. También me costó mantener los cambios organizados y asegurar que pudiera regresar al estado anterior sin perder la estructura original. Por eso utilicé Alembic para controlar las migraciones.
=======
**Estudiante:** [Nombre completo]  
**Matrícula:** [Número de control]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué
>>>>>>> upstream/main

**Resultado esperado:** Tu migración se verá así

> Pega aquí la salida de la celda de verificación (los casos en verde) o describe exactamente qué obtuviste.

<<<<<<< HEAD
### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Python, SQLAlchemy, SQLite y Alembic en Google Colab. |
| **Rol (R)** | Desarrollador encargado de configurar modelos ORM y migraciones de bases de datos. |
| **Especificación (E)** | Crear el modelo Libro con id, titulo y anio. Configurar Alembic y crear una migración con upgrade y downgrade. |
| **Output (O)** | Archivos modelos.py, alembic.ini, migrations/env.py y 0001_crear_libros.py funcionando correctamente. |

### 2.2 Prompt Estructurado
```text
[Actúa como un desarrollador especializado en Python, SQLAlchemy y Alembic. Necesito realizar una actividad de migraciones de bases de datos en Google Colab.

Quiero crear una tabla llamada libros con los campos id, titulo y anio.
Necesito los siguientes archivos:

modelos.py con la clase Base y el modelo Libro.
alembic.ini con la configuración de SQLite.
migrations/env.py conectado a los metadatos de Base.
migrations/versions/0001_crear_libros.py con las funciones upgrade() y downgrade().

El código debe ser sencillo, organizado y fácil de entender como estudiante. La migración debe crear la tabla y también permitir eliminarla correctamente. Explícame dónde colocar cada código y cómo comprobar que funciona.]
=======
```text
[Pega aquí la salida de la verificación]
>>>>>>> upstream/main
```

## 2. Criterios de aceptación

- [ ] El modelo Libro existe
- [ ] Alembic está configurado
- [ ] Env.py conoce los metadatos
- [ ] La migración crea y revierte la tabla libros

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
El modelo de IA proporcionó el código para crear los cuatro archivos solicitados:

modelos.py: define la clase Base y el modelo Libro con sus tres campos.
alembic.ini: configura Alembic y la conexión con la base de datos biblioteca.db.
migrations/env.py: conecta Alembic con los metadatos del modelo Base.
0001_crear_libros.py: contiene upgrade() para crear la tabla y downgrade() para eliminarla.

También se utilizó SQLite para comprobar que la migración se ejecutara correctamente.

<<<<<<< HEAD
---
## Evidencia Verificada 

✅ El modelo Libro existe

✅ Alembic está configurado

✅ Env.py conoce los metadatos

------------------------------------------------------------------------------

RESULTADO: 3/3 comprobaciones correctas. ¡Resultado logrado!
=======
## 4. Decisiones de diseño
>>>>>>> upstream/main

- ¿Qué estructura elegiste y por qué?
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?

<<<<<<< HEAD
* [ x ] Se ejecutó correctamente alembic upgrade head para crear la tabla libros.
* [ x ] Se comprobó que la tabla contiene los campos id, titulo y anio.
* [ x ] Se ejecutó alembic downgrade base para eliminar la tabla.
* [ x ] Se comprobó que la tabla libros ya no existía después de revertir la migración.
* [ x ] El verificador confirmó los criterios de aceptación de la actividad.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> En esta actividad no se trabajó con códigos HTTP ni seguridad de una API. El problema que encontré fue que Alembic no reconocía el archivo modelos.py al ejecutar la migración. Lo corregí configurando la ruta del proyecto en env.py para que pudiera encontrar el modelo Base y reconocer sus metadatos.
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
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion24.html

---
<<<<<<< HEAD
**Firma digital:** [@Orlando-01-hub]
=======
**Firma digital:** [Usuario de GitHub]
>>>>>>> upstream/main
