# Bitácora de la Sesión 11 — Arquitectura en Capas: Router, Servicio y Capa de Datos

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
<<<<<<< HEAD
**Estudiante:** [Orlando Tec Ciau]  
**Matrícula:** [23531101]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Separación manual de controladores y lógica  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La mayor dificultad fue organizar el código en diferentes archivos, porque al principio toda la lógica podía estar dentro de un solo archivo. Tuve que identificar qué función correspondía a cada capa. También fue necesario separar las rutas, las reglas para crear libros y el almacenamiento de los datos, procurando que la API siguiera funcionando correctamente.
=======
**Estudiante:** [Nombre completo]  
**Matrícula:** [Número de control]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué
>>>>>>> upstream/main

**Resultado esperado:** El mismo contrato, ahora repartido en capas

> Pega aquí la salida de la celda de verificación (los casos en verde) o describe exactamente qué obtuviste.

<<<<<<< HEAD
### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Python 3.13, FastAPI y Pydantic trabajando en Google Colab, con almacenamiento de libros en memoria.|
| **Rol (R)** | Arquitecto de software senior especialista en APIs RESTful y Seguridad Web |
| **Especificación (E)** | Separar la API en cuatro archivos: app.py, router.py, servicio.py y repositorio.py. Mantener las rutas GET y POST, con respuestas HTTP 200, 201 y validación 422. |
| **Output (O)** | Cuatro archivos Python funcionales, organizados por responsabilidades y respetando el contrato HTTP solicitado. |

### 2.2 Prompt Estructurado
```text
[Estoy trabajando en una API de biblioteca para el
curso de Desarrollo de Aplicaciones Web.

Rol:
Necesito que actúes como arquitecto de software
y me ayudes a organizar correctamente el proyecto.

Especificación:
Divide la aplicación en cuatro archivos:

1. app.py: crea la aplicación FastAPI e incluye el router.
2. router.py: define las rutas GET y POST de libros.
3. servicio.py: contiene la lógica para crear y listar libros.
4. repositorio.py: almacena y recupera los libros en memoria.

Mantén el contrato HTTP:
- GET /api/libros debe responder 200.
- POST /api/libros debe responder 201.
- Los datos inválidos deben responder 422.

No mezcles las responsabilidades de las capas.
El router no debe manejar directamente el almacenamiento
y el repositorio no debe importar FastAPI.

Output:
Entrega el código completo de los cuatro archivos,
explicando brevemente la responsabilidad de cada uno
y respetando el funcionamiento de la API.]
=======
```text
[Pega aquí la salida de la verificación]
>>>>>>> upstream/main
```

## 2. Criterios de aceptación

<<<<<<< HEAD
## 3. Código Devuelto por el Modelo
```python
# La IA propuso separar el proyecto en cuatro archivos:
 app.py: crea la aplicación FastAPI e incorpora el router.

router.py: define las rutas GET y POST y valida los datos recibidos mediante Pydantic.

servicio.py: contiene las funciones para crear y consultar libros.

repositorio.py: guarda los libros en una lista en memoria y asigna un ID automáticamente.
=======
- [ ] El listado inicia vacío → HTTP 200
- [ ] El servicio crea un libro → HTTP 201
- [ ] El listado conserva el contrato → HTTP 200
- [ ] La validación del router sigue funcionando → HTTP 422
- [ ] Existe la capa de router
- [ ] La app incluye el router
- [ ] Existe la capa de servicio
- [ ] Existe la capa de repositorio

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
* [ x ] El listado inicial de libros responde con HTTP 200.
* [ x ] El servicio permite crear un libro con HTTP 201.
* [ x ] El listado conserva la estructura esperada.
* [ x ] Los datos inválidos responden con HTTP 422.
* [ x ] Existe el archivo router.py.
* [ x ] app.py incluye correctamente el router.
* [ x ] Existe el archivo servicio.py.
* [ x ] Existe el archivo repositorio.py.
### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> El principal aspecto que tuve que revisar fue que las validaciones de los datos se mantuvieran en el router. También comprobé que cada archivo tuviera su responsabilidad y que el repositorio no dependiera de FastAPI. De esta manera se conservó el código HTTP 422 para los datos inválidos y el funcionamiento esperado de la API.

La verificación permitió comprobar que la separación de archivos no modificara las respuestas HTTP originales.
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
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion11.html

---
<<<<<<< HEAD
**Firma digital:** [Orlando Tec Ciau]
=======
**Firma digital:** [Usuario de GitHub]
>>>>>>> upstream/main
