# Bitácora de la Sesión 30 — Hito 3: API Persistente con ORM, Migraciones y Blindaje OWASP

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Orlando Tec Ciau]  
**Matrícula:** [23531101]  
**Track:** [Python/FastAPI]  
**Fecha:** [04/12/2026]

---

## 1. Resultado al que llegué

**Resultado obtenido:** La verificación final de mi archivo `app.py` aprobó los cinco casos establecidos para el Hito 3. También se confirmó la existencia de persistencia real y la configuración de CORS.

**Salida final del verificador:**

```text
VERIFICACIÓN DEL RESULTADO · 5 casos · app.py
==============================================================================
✅ 01. Crear un libro persistente
✅ 02. Listar los libros persistidos
✅ 03. La búsqueda resiste inyección
✅ 04. CORS autoriza el origen permitido
✅ 05. El healthcheck responde
------------------------------------------------------------------------------
RESULTADO: 5/5 casos correctos. ¡Resultado logrado!

✅ Hay persistencia real
✅ CORS está configurado
```

## 2. Criterios de aceptación

- [x] Crear un libro persistente → HTTP 201
- [x] Listar los libros persistidos → HTTP 200
- [x] La búsqueda resiste inyección → HTTP 200
- [x] CORS autoriza el origen permitido → HTTP 200
- [x] El healthcheck responde → HTTP 200
- [x] Hay persistencia real
- [x] CORS está configurado

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Actividad de Desarrollo de Aplicaciones Web DAB-2201, realizada con Python y FastAPI. La API administra libros y utiliza SQLite para conservar los registros. |
| **Rol** | La IA asumió el papel de desarrollador backend y asesor de seguridad para ayudar a implementar y revisar el contrato de la API. Yo revisé el resultado y ejecuté el verificador. |
| **Especificación** | Implementar `POST /api/libros` para crear libros (HTTP 201), `GET /api/libros` para listarlos (HTTP 200), `GET /api/libros/buscar` con consultas seguras contra inyección SQL, CORS para el origen `https://app.ejemplo.com` y `GET /health` con respuesta `{"status":"ok"}` (HTTP 200). Los datos deben guardarse de forma persistente. |
| **Output** | Archivo `app.py` funcional, ejecución de los casos de prueba del Hito 3 y bitácora en Markdown con resultados, decisiones, correcciones y evidencias. |

### Prompt que utilicé

```text
Actúa como desarrollador backend experto en Python y FastAPI. Ayúdame a completar el Hito 3 de mi API de libros. Necesito persistencia real con SQLite, una ruta POST para crear libros, una ruta GET para listarlos, búsqueda segura mediante consultas parametrizadas para evitar inyección SQL, CORS que permita https://app.ejemplo.com y un endpoint GET /health que responda {"status":"ok"}. Respeta los códigos HTTP del contrato y explica cómo ejecutar el verificador. Revisa los resultados sin inventar pruebas que no se hayan ejecutado.
```

## 4. Decisiones de diseño

- **¿Qué estructura elegiste y por qué? R.-** Elegí implementar la API desde el archivo principal `app.py` y utilizar SQLite para guardar los libros. Esta estructura permitió mantener la práctica sencilla y comprobar que los registros se conservaran, en lugar de depender solamente de variables en memoria.

- **¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio? R.-** En las rutas validé los datos que recibe la API, los parámetros de búsqueda y las respuestas HTTP. En el acceso a la base de datos dejé las operaciones para guardar, consultar y buscar libros, utilizando consultas parametrizadas para que los datos recibidos no se ejecuten como instrucciones SQL.

- **¿Qué cambiarías si mañana otro equipo consumiera tu API? R.-** Mejoraría la documentación de los endpoints, agregaría ejemplos de solicitudes y respuestas, definiría con claridad los errores y prepararía más pruebas automatizadas. También mantendría CORS limitado a los orígenes autorizados.

## 5. Errores, hallazgos y correcciones

- **¿Qué caso de la verificación falló primero? R.-** En la ejecución final que entregué no quedó ningún caso fallido. Los cinco casos terminaron correctamente, por lo que no puedo señalar un primer fallo de esa ejecución.

- **¿Qué aprendiste al corregirlo? R.-** Aprendí que debo comprobar toda la API y no solamente que una ruta responda. Es importante verificar que los libros se guarden, que la búsqueda no permita inyección SQL, que CORS autorice el origen indicado y que el healthcheck funcione.

- **¿Qué harías distinto la próxima vez? R.-** Probaría cada endpoint desde que lo desarrollo y volvería a ejecutar todos los casos después de cada cambio. También comprobaría la persistencia reiniciando la aplicación y revisaría los resultados antes de preparar la entrega.

## 6. Evidencia

- **Commit:** [Agregar aquí el enlace al commit de la Sesión 30 cuando esté publicado.]
- **Cuaderno ejecutado:** https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/laboratorios/sesion30/sesion30_laboratorio.ipynb
- **Bitácora:** https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/auditorias/auditorias_sesion30.md
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion30.html

---

**Firma digital:** [Orlando-01-hub]
