# Bitácora de la Sesión 38 — Tareas en Segundo Plano (Background Tasks) Asíncronas

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** Orlando Tec Ciau  
**Matrícula:** 23531101  
**Track:** Python / FastAPI  
**Fecha:** 09/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** La API acepta un reporte, programa su procesamiento en segundo plano, permite consultar su estado y registra el correo en un archivo de log.

**Salida guardada en el cuaderno ejecutado:**

```text
VERIFICACIÓN DEL RESULTADO · 3 casos · app.py
✅ 01. El reporte se acepta de inmediato
✅ 02. La tarea se consulta por id
✅ 03. Una tarea inexistente es 404
RESULTADO: 3/3 casos correctos. ¡Resultado logrado!

✅ El trabajo quedó registrado en el log
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!

✅ Se usa BackgroundTasks
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!
```

**Total:** 5/5 comprobaciones correctas.

El POST `/api/reportes` devuelve HTTP 202 con un identificador y el estado `en_proceso`. La consulta de esa tarea devuelve HTTP 200 con estado `completado`, y una tarea inexistente devuelve HTTP 404.

**Contenido del log comprobado:**

```text
ana@ejemplo.com
```

La comprobación guardada en el cuaderno confirma que `ana@ejemplo.com` aparece en `reportes.log`.

**Tiempo de respuesta:** El cuaderno guardado no muestra una medición numérica del tiempo de respuesta. Por ello, no registro un valor inventado; queda pendiente añadir la medición si se requiere como evidencia cuantitativa.

## 2. Criterios de aceptación

- [x] El reporte se acepta de inmediato → HTTP 202.
- [x] La tarea se consulta por id → HTTP 200.
- [x] Una tarea inexistente es 404 → HTTP 404.
- [x] El trabajo quedó registrado en `reportes.log`.
- [x] Se usa `BackgroundTasks`.

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Python 3.13.18, FastAPI y Pydantic, ejecutado en Google Colab. |
| **Rol** | Ingeniero de software especializado en APIs REST y tareas en segundo plano con FastAPI. |
| **Especificación** | Implementar POST `/api/reportes` con respuesta HTTP 202; programar el procesamiento mediante `BackgroundTasks`; guardar el correo en `reportes.log`; consultar el estado con GET `/api/reportes/{tarea_id}` y devolver HTTP 404 cuando la tarea no exista. |
| **Output** | Archivo `app.py`, respuestas JSON con identificador y estado, y archivo `reportes.log` con el correo procesado. |

### Prompt que utilicé

El cuaderno no conserva el texto literal de un prompt enviado a la IA. El requerimiento técnico que guié fue:

```text
Actúa como ingeniero de software especializado en Python y FastAPI.
Implementa una API de reportes que reciba un correo mediante POST
/api/reportes y responda HTTP 202 con tarea_id y estado en_proceso.
Usa BackgroundTasks para registrar el correo en reportes.log y
actualizar el estado a completado. Permite consultar la tarea mediante
GET /api/reportes/{tarea_id} con HTTP 200 y devuelve HTTP 404 si no existe.
Entrega el código completo en app.py.
```

## 4. Decisiones de diseño

- **¿Qué estructura elegiste y por qué?**  
  Utilicé un diccionario llamado `tareas` para almacenar temporalmente el identificador y el estado de cada reporte. Generé los identificadores con UUID para evitar que se repitan. También utilicé una función independiente para procesar el reporte y escribir el correo en el log.

- **¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?**  
  Validé el correo de entrada mediante el modelo Pydantic con `EmailStr`. La lógica de negocio se encarga de crear la tarea, programar el trabajo en segundo plano, registrar el correo y actualizar el estado.

- **¿Qué cambiarías si mañana otro equipo consumiera tu API?**  
  Agregaría documentación de los modelos de respuesta y errores, autenticación y persistencia de tareas en una base de datos. Así, los estados no dependerían de un diccionario en memoria y podrían consultarse después de reiniciar el servicio.

## 5. Errores, hallazgos y correcciones

- **¿Qué caso de la verificación falló primero?**  
  En la ejecución guardada no aparece ningún caso fallido. Los tres casos HTTP y las dos comprobaciones adicionales finalizaron correctamente.

- **¿Qué aprendiste al corregirlo?**  
  La ejecución registrada no muestra una corrección posterior a un fallo. El principal aprendizaje fue que debía instalar `email-validator` para utilizar `EmailStr` y validar correctamente el correo recibido.

- **¿Qué harías distinto la próxima vez?**  
  Mediría y guardaría el tiempo de respuesta, revisaría el contenido completo del log y añadiría persistencia para conservar el estado de las tareas.

## 6. Evidencia

- **Commit:** Se registra con el commit de esta bitácora en GitHub.
- **Cuaderno ejecutado:** [Copia_de_sesion38_laboratorio.ipynb](https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/auditorias/Copia_de_sesion38_laboratorio.ipynb)
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion38.html

---

**Firma digital:** Orlando-01-hub  
**Mensaje de commit:** `Finalizado_sesion38`
