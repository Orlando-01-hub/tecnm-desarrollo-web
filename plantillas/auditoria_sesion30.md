# Bitácora de la Sesión 30 — Hito 3: API Persistente con ORM, Migraciones y Blindaje OWASP

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** Orlando Tec Ciau  
**Matrícula:** 23531101  
**Track:** Python / FastAPI  
**Fecha:** 04/12/2026

---

## 1. Resultado al que llegué

**Resultado obtenido:** La verificación final de mi API fue satisfactoria: los cinco casos HTTP pasaron correctamente. También se reportó que existe persistencia real y que CORS está configurado.

Salida obtenida en el cuaderno:

```text
==============================================================================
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
| **Contexto** | Proyecto académico de Desarrollo de Aplicaciones Web, desarrollado con Python y FastAPI. La API administra libros y utiliza una base de datos SQLite para conservar los registros. |
| **Rol** | La IA actuó como asistente técnico para orientar la implementación, revisar errores y ayudar a comprobar que la API cumpliera el contrato solicitado. |
| **Especificación** | Implementar las rutas para crear y listar libros, buscar por título de forma segura, permitir el origen autorizado mediante CORS y responder en `/health`. Respetar los códigos HTTP esperados y comprobar la persistencia. |
| **Output** | Código Python para la API y una salida de verificación donde se muestran los cinco casos aprobados. |

### Prompt de trabajo

```text
Actúa como asistente técnico para mi práctica de Desarrollo de Aplicaciones Web con Python y FastAPI. Ayúdame a implementar y revisar una API de libros con persistencia en SQLite. Debe permitir crear libros, listarlos y buscarlos por título de forma segura contra inyección SQL; configurar CORS para el origen https://app.ejemplo.com y agregar el endpoint /health que responda {"status":"ok"}. Respeta los códigos HTTP del contrato y ayúdame a ejecutar las pruebas para comprobar cada requisito. Explica los cambios paso a paso y no des por aprobado algo que no haya sido verificado.
```

## 4. Decisiones de diseño

- **¿Qué estructura elegiste y por qué?**  
  Elegí Python con FastAPI y SQLite porque permiten construir una API sencilla, probar sus rutas mediante HTTP y conservar los libros en una base de datos local. Esta estructura es adecuada para demostrar la persistencia de la información en la práctica.

- **¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?**  
  En las rutas de la API comprobé las solicitudes, los parámetros de búsqueda y las respuestas HTTP. La operación de crear, consultar y buscar libros corresponde a la lógica de la aplicación y al acceso a los datos. Para la búsqueda se verificó que una entrada maliciosa no provocara una inyección.

- **¿Qué cambiarías si mañana otro equipo consumiera tu API?**  
  Documentaría mejor cada endpoint, sus parámetros y ejemplos de respuesta; también agregaría pruebas automatizadas y mensajes de error uniformes para facilitar la integración con otros sistemas.

## 5. Errores, hallazgos y correcciones

- **¿Qué caso de la verificación falló primero?**  
  En la evidencia final que conservo no aparece un caso fallido: los cinco casos se muestran en verde. Por eso no puedo afirmar cuál falló primero en una ejecución anterior.

- **¿Qué aprendiste al corregirlo?**  
  Aprendí que no basta con que la API responda; también hay que comprobar que los datos se conserven, que la búsqueda sea segura y que CORS permita únicamente el origen esperado.

- **¿Qué harías distinto la próxima vez?**  
  Ejecutaría las pruebas desde el inicio, una por una, y guardaría también las salidas de los errores intermedios para documentar qué problema apareció y cómo lo solucioné.

## 6. Evidencia

- **Commit de esta bitácora:** [Se agregará el enlace del commit después de publicar esta actualización.]
- **Cuaderno de la Sesión 30:** https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/laboratorios/sesion30/sesion30_laboratorio.ipynb
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion30.html
- **Bitácora completada:** https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/plantillas/auditoria_sesion30.md

**Nota sobre la evidencia:** La salida compartida demuestra los cinco casos aprobados, la persistencia y CORS. Para acreditar por separado el uso de ORM y las migraciones, se deben adjuntar las evidencias concretas de esas herramientas si fueron implementadas en el proyecto.

---
**Firma digital:** Orlando-01-hub
