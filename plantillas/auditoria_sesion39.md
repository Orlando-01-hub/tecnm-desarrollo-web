# Bitácora de la Sesión 39 — Monitoreo, Métricas de Salud (/health) y Profiling Web

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** Orlando Tec Ciau  
**Matrícula:** 23531101  
**Track:** Python / FastAPI  
**Fecha:** 10/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Implementar endpoints para comprobar la salud de la API, la conexión con la base de datos y las métricas básicas de actividad.

La implementación se realizó con Python, FastAPI, SQLAlchemy y SQLite. Se desarrollaron los endpoints `/health` y `/api/metricas`.

**Salida de la celda de verificación registrada en el cuaderno:**

```text
==============================================================================
VERIFICACIÓN DEL RESULTADO · 3 casos · app.py
==============================================================================
✅ 01. El servicio sano responde 200
✅ 02. El fallo simulado responde 503
✅ 03. Las métricas están disponibles
------------------------------------------------------------------------------
RESULTADO: 3/3 casos correctos. ¡Resultado logrado!
```

## 2. Criterios de aceptación

- [x] El servicio sano responde 200 → HTTP 200
- [x] El fallo simulado responde 503 → HTTP 503
- [x] Las métricas están disponibles → HTTP 200

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Python 3.13.18, FastAPI, SQLAlchemy y SQLite. Entorno de ejecución Google Colab. |
| **Rol** | Desarrollador backend encargado de implementar y verificar endpoints de salud y métricas de un servicio web. |
| **Especificación** | GET `/health` consulta la base de datos mediante `SELECT 1` y responde HTTP 200 con status ok, db ok y version 1.0.0. El parámetro `simular_fallo=true` devuelve HTTP 503 con status error y db error. GET `/api/metricas` devuelve uptime y version. Las respuestas no deben exponer secretos ni rutas internas. |
| **Output** | Archivo `app.py` con los endpoints de monitoreo, respuestas JSON y los tres criterios de aceptación verificados. |

### Prompt que utilicé

El siguiente prompt se redacta como síntesis del contrato de la actividad:

```text
Actúa como desarrollador backend especializado en Python y FastAPI.
Implementa un sistema de monitoreo que cumpla este contrato:

1. GET /health debe comprobar la conexión a la base de datos mediante SELECT 1
   y responder HTTP 200 con status ok, db ok y version 1.0.0.
2. GET /health?simular_fallo=true debe responder HTTP 503
   con status error, db error y version 1.0.0.
3. GET /api/metricas debe responder HTTP 200 con uptime y version.
4. Utiliza SQLAlchemy y SQLite.
5. No expongas secretos ni rutas internas.
6. Entrega un app.py completo que pueda verificarse con los casos de aceptación.
```

## 4. Decisiones de diseño

- Utilicé FastAPI para definir los endpoints de monitoreo de manera organizada.
- Elegí SQLAlchemy y SQLite para comprobar la base de datos con una consulta breve `SELECT 1`.
- Utilicé `JSONResponse` para establecer el código HTTP 503 y el formato JSON esperado cuando se presenta un fallo.
- Calculé el tiempo de actividad con la función `time()` y lo devolví en el endpoint de métricas.
- Separé el endpoint de salud del endpoint de métricas para facilitar su comprobación.
- Si otro equipo consumiera la API, documentaría los endpoints y mantendría respuestas de error consistentes.

## 5. Errores, hallazgos y correcciones

En la prueba manual registrada inicialmente, la respuesta de fallo apareció con la propiedad `detail`, debido al uso de `HTTPException`. Para cumplir el formato exacto del contrato, se utilizó `JSONResponse` con estado 503 y el cuerpo JSON requerido.

La verificación final guardada en el cuaderno reportó los tres casos correctos (3/3). Sin embargo, la salida de la prueba manual conservada muestra todavía el formato anterior con `detail`; por ello, conviene volver a ejecutar esa celda para que todas las evidencias del cuaderno sean consistentes.

Aprendí que un healthcheck debe verificar las dependencias críticas y no solamente que el proceso esté activo. También comprendí la importancia de comparar el formato exacto de las respuestas con el contrato.

## 6. Evidencia

- **Commit:** Se registrará al publicar esta bitácora en el repositorio.
- **Cuaderno ejecutado:** [Copia_de_sesion39_laboratorio.ipynb](https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/auditorias/Copia_de_sesion39_laboratorio.ipynb)
- **Bitácora:** `auditorias/auditoria_sesion39.md`
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion39.html

---

**Firma digital:** Orlando-01-hub
