# Bitácora de la Sesión 12 — Inyección de Dependencias (FastAPI Depends / Contenedor IoC)

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
<<<<<<< HEAD
**Estudiante:** [Orlando Tec Ciau]  
**Matrícula:** [23531101]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Inyector de dependencias manual por funciones  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad fue mantener los datos de los libros entre diferentes peticiones y evitar crear un repositorio nuevo cada vez. También fue necesario validar que los datos enviados fueran correctos para evitar errores en la API.
=======
**Estudiante:** [Nombre completo]  
**Matrícula:** [Número de control]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué
>>>>>>> upstream/main

**Resultado esperado:** Tu endpoint recibirá el repositorio inyectado

> Pega aquí la salida de la celda de verificación (los casos en verde) o describe exactamente qué obtuviste.

<<<<<<< HEAD
### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | FastAPI con Python 3.13, utilizando Google Colab y las herramientas instaladas para el desarrollo de la API.|
| **Rol (R)** | Arquitecto de software especializado en APIs REST e inyección de dependencias. |
| **Especificación (E)** | Implementar un repositorio en memoria, una función get_repositorio() y utilizar Depends() en los endpoints para recibir la dependencia. |
| **Output (O)** | Archivo app.py funcional con modelos Pydantic, diagnóstico del repositorio y endpoints GET y POST con códigos HTTP correctos. |

### 2.2 Prompt Estructurado
```text
[Estoy trabajando con Python y FastAPI en Google Colab.

Requisitos:
1. Crear una clase llamada RepositorioMemoria.
2. Crear una función get_repositorio() que devuelva una instancia del repositorio.
3. Utilizar Depends(get_repositorio) en los endpoints.
4. Crear GET /api/diagnostico que devuelva el nombre del repositorio.
5. Crear POST /api/libros que registre libros y responda HTTP 201.
6. Crear GET /api/libros que muestre los libros registrados.
7. Validar los datos utilizando Pydantic y responder HTTP 422 cuando sean inválidos.
8. Mantener los datos utilizando una instancia compartida del repositorio.
Output:
Entregar el código completo de app.py, organizado y funcional,
respetando los códigos HTTP establecidos en el contrato.]
=======
```text
[Pega aquí la salida de la verificación]
>>>>>>> upstream/main
```

## 2. Criterios de aceptación

<<<<<<< HEAD
## 3. Código Devuelto por el Modelo
```python
# El modelo proporcionó el código de app.py, utilizando FastAPI, Pydantic y Depends.
Se implementaron:
La clase RepositorioMemoria.
Los modelos LibroEntrada y LibroSalida.
La función get_repositorio().
El endpoint /api/diagnostico.
El endpoint POST /api/libros.
El endpoint GET /api/libros.
=======
- [ ] El diagnóstico revela el repositorio inyectado → HTTP 200
- [ ] El endpoint inyectado crea un libro → HTTP 201
- [ ] El repositorio conserva el estado → HTTP 200
- [ ] La validación sigue en el borde → HTTP 422
- [ ] El endpoint usa Depends
- [ ] Existe la función de inyección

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
## 4. Fase 3: El Auditor (Resultados del Test Harness HTTP)
*Pruebas ejecutadas:* Pruebas de ciclo de vida de dependencias por request 

* [ x ] Respuestas HTTP correctas: 200 OK, 201 Created y 422 Unprocessable Entity.
* [ x ] Se verificó que el repositorio conserva los libros registrados.
* [ x ] Se comprobó que los endpoints utilizan Depends().
* [ x ] Se comprobó que existe la función get_repositorio().
* [ x ] Se verificó que los datos inválidos sean rechazados mediante Pydantic.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> Un error que podía presentarse era que el repositorio no conservara los libros registrados si se creaba una instancia nueva en cada petición. Lo corregí utilizando una instancia compartida mediante get_repositorio(). También comprobé que los datos incorrectos fueran rechazados con el código HTTP 422.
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
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion12.html

---
<<<<<<< HEAD
**Firma digital:** [Orlando Tec Ciau]
=======
**Firma digital:** [Usuario de GitHub]
>>>>>>> upstream/main
