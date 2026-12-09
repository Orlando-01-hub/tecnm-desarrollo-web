# Bitácora de la Sesión 34 — Integración Frontend: Fetch API y JavaScript Asíncrono

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** Orlando Tec Ciau  
**Matrícula:** [23531101]  
**Track:** Python/FastAPI  
**Fecha:** 08/12/2026

---

## 1. Resultado al que llegué

**Resultado obtenido:** Elaboré una página HTML que carga un cliente JavaScript y consume la API de libros mediante Fetch API y funciones asíncronas. El cliente valida las respuestas HTTP, procesa los datos JSON, muestra los libros en la lista de la página y permite realizar peticiones autenticadas mediante un token Bearer.

Salida de la verificación guardada en el cuaderno:

```text
✅ El cliente usa fetch, valida la respuesta y autentica
✅ La página carga el cliente
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!
```

## 2. Criterios de aceptación

- [x] El cliente usa fetch, valida la respuesta y autentica.
- [x] La página carga el cliente.

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | JavaScript, HTML5 y una API desarrollada con Python y FastAPI en Google Colab. El entorno de laboratorio utiliza Python 3.13.18. |
| **Rol** | Desarrollador frontend especializado en JavaScript asíncrono y consumo de APIs REST. |
| **Especificación** | Crear un cliente que consulte `/api/libros` mediante fetch y async/await; compruebe `respuesta.ok` antes de procesar el JSON; muestre los libros en el elemento `#lista`; envíe información con `JSON.stringify`; y consulte `/api/perfil` utilizando el encabezado `Authorization: Bearer`. |
| **Output** | Los archivos `index.html` y `app.js`, listos para ejecutar y verificar. |

### Prompt que utilicé

```text
Actúa como desarrollador frontend especializado en JavaScript asíncrono
y consumo de APIs REST.

Ayúdame a crear index.html y app.js para una biblioteca que consume
una API desarrollada con FastAPI.

Utiliza fetch y async/await para consultar /api/libros.
Verifica respuesta.ok antes de convertir la respuesta a JSON.
Muestra los libros en el elemento HTML con id="lista".
Para enviar datos, utiliza JSON.stringify.
Para consultar /api/perfil, envía el token mediante
Authorization: Bearer.

Incluye manejo de errores con try/catch y entrega el código
completo para que cumpla los criterios del laboratorio.
```

## 4. Decisiones de diseño

- Separé la estructura de la página en `index.html` y la lógica de consumo de la API en `app.js`, para mantener el código organizado.
- Utilicé `async/await` junto con `fetch` para realizar las solicitudes de manera asíncrona.
- Validé `respuesta.ok` antes de procesar el JSON, porque una respuesta HTTP de error no necesariamente rechaza la promesa de fetch.
- Agregué un bloque `try/catch` y un mensaje para informar cuando no se pueden cargar los libros.
- Para otro equipo que consuma la API, documentaría las rutas, el formato de los datos y la forma de enviar el token de autenticación.

## 5. Errores, hallazgos y correcciones

- **¿Qué caso de la verificación falló primero?** En la ejecución guardada no se reportaron fallos; los dos criterios resultaron correctos.
- **¿Qué aprendí al corregirlo?** Comprendí cómo utilizar fetch con async/await y por qué es necesario comprobar `respuesta.ok` antes de convertir la respuesta a JSON.
- **¿Qué haría distinto la próxima vez?** Revisaría por separado la carga de la página, las peticiones a la API y el manejo de errores antes de ejecutar la verificación final.

## 6. Evidencia

- **Commit:** [Historial de commits del repositorio](https://github.com/Orlando-01-hub/tecnm-desarrollo-web/commits/main/)
- **Cuaderno ejecutado:** https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/auditorias/sesion34_laboratorio.ipynb
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion34.html

---

**Firma digital:** `@Orlando-01-hub`
