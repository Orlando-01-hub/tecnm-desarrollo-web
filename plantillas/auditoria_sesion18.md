# Bitácora de la Sesión 18 — Rate Limiting, Throttling y Prevención de Abuso

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
<<<<<<< HEAD
**Estudiante:** [Orlando Tec Ciau]  
**Matrícula:** [23531101]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Contador manual de peticiones por IP en memoria  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La dificultad fue controlar las peticiones de cada cliente y calcular correctamente el tiempo de espera. También fue necesario evitar que un cliente afectara el límite de los demás.
=======
**Estudiante:** [Nombre completo]  
**Matrícula:** [Número de control]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué
>>>>>>> upstream/main

**Resultado esperado:** Tu límite de peticiones se verá así

> Pega aquí la salida de la celda de verificación (los casos en verde) o describe exactamente qué obtuviste.

<<<<<<< HEAD
### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Python con FastAPI en Google Colab. |
| **Rol (R)** | Desarrollador backend especializado en APIs y seguridad web. |
| **Especificación (E)** | Permitir tres peticiones por IP cada 60 segundos y responder 429 en la cuarta, incluyendo Retry-After. |
| **Output (O)** | Archivo app.py funcional, respuestas JSON y pruebas HTTP correctas. |

### 2.2 Prompt Estructurado
```text
[Actúa como desarrollador backend especializado en FastAPI y seguridad web. Implementa un límite de tres peticiones por cliente en una ventana de 60 segundos para el endpoint GET /api/recurso. Las primeras tres peticiones deben responder HTTP 200 y la cuarta HTTP 429, incluyendo el encabezado Retry-After. Utiliza contadores independientes por IP, almacenamiento en memoria y respuestas JSON. El código debe cumplir los criterios de verificación.

]
=======
```text
[Pega aquí la salida de la verificación]
>>>>>>> upstream/main
```

## 2. Criterios de aceptación

<<<<<<< HEAD
## 3. Código Devuelto por el Modelo
```python
# Se utilizó Python con FastAPI para implementar el control de peticiones mediante un contador independiente por dirección IP. Se agregó una ventana de 60 segundos, control de concurrencia y una respuesta HTTP 429 con el encabezado Retry-After cuando se supera el límite.
=======
- [ ] Primera petición permitida → HTTP 200
- [ ] Segunda petición permitida → HTTP 200
- [ ] Tercera petición permitida → HTTP 200
- [ ] La cuarta petición se limita → HTTP 429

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
* [ x ] Primera petición: HTTP 200 OK.
* [ x ] Segunda petición: HTTP 200 OK.
* [ x ] Tercera petición: HTTP 200 OK.
* [ x ] Cuarta petición: HTTP 429 Too Many Requests.
* [ x ] Se incluye el encabezado Retry-After.
* Las respuestas utilizan formato JSON.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> La verificación permitió comprobar que era necesario controlar correctamente la cuarta petición y agregar el encabezado Retry-After. Se corrigió mediante un contador por IP y el cálculo del tiempo restante de la ventana de 60 segundos.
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
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion18.html

---
<<<<<<< HEAD
**Firma digital:** [Orlando Tec Ciau]
=======
**Firma digital:** [Usuario de GitHub]
>>>>>>> upstream/main
