# Bitácora de la Sesión 30 — Hito 3: API Persistente con ORM, Migraciones y Blindaje OWASP

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** Orlando Tec Ciau  
**Matrícula:** [Completar con número de control]  
**Track:** Python / FastAPI  
**Fecha:** 04/12/2026

---

## 1. Resultado al que llegué

**Resultado obtenido:** 5/5 casos correctos en la verificación final.

```text
VERIFICACIÓN DEL RESULTADO · 5 casos · app.py
✅ 01. Crear un libro persistente
✅ 02. Listar los libros persistidos
✅ 03. La búsqueda resiste inyección
✅ 04. CORS autoriza el origen permitido
✅ 05. El healthcheck responde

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
| **Contexto** | Proyecto de Desarrollo de Aplicaciones Web DAB-2201, implementado con Python y FastAPI. Se utiliza SQLite para guardar los libros de forma persistente y se verifica mediante pruebas HTTP. |
| **Rol** | Actuar como desarrollador backend y auditor técnico, proponiendo una API funcional, segura y comprobable, sin sustituir la revisión del estudiante. |
| **Especificación** | Crear `POST /api/libros` (201), listar con `GET /api/libros` (200), buscar mediante `GET /api/libros/buscar?titulo=...` con consultas parametrizadas, permitir el origen CORS `https://app.ejemplo.com` y responder en `GET /health` con `{"status":"ok"}` (200). Los datos deben persistir en SQLite y la búsqueda debe resistir entradas de inyección SQL. |
| **Output** | Entregar el archivo completo `app.py`, instrucciones para ejecutar y verificar, y una bitácora en Markdown con resultados, decisiones y evidencias. |

### Prompt que utilicé

```text
Actúa como desarrollador backend experto en Python y FastAPI. Ayúdame a implementar el Hito 3 con persistencia real en SQLite, endpoints para crear y listar libros, búsqueda segura mediante consultas parametrizadas, CORS permitido únicamente para https://app.ejemplo.com y un endpoint GET /health que responda {"status":"ok"}. Respeta los códigos HTTP del contrato y entrega el archivo app.py completo. Después revisa el resultado con los cinco casos de verificación y explica cualquier corrección necesaria.
```

## 4. Decisiones de diseño

- **¿Qué estructura elegiste y por qué?**  
  Elegí mantener la API organizada en un archivo principal `app.py` para esta práctica y utilizar SQLite como almacenamiento persistente. Así puedo ejecutar y verificar el servicio de manera sencilla, conservando los datos fuera de la memoria del programa.

- **¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?**  
  En las rutas validé los datos recibidos y los parámetros de búsqueda, además de responder con los códigos HTTP establecidos. En la lógica de acceso a datos dejé las operaciones de consulta y escritura en SQLite, utilizando parámetros para evitar que el texto recibido se interprete como instrucciones SQL.

- **¿Qué cambiarías si mañana otro equipo consumiera tu API?**  
  Documentaría con mayor detalle los esquemas de entrada y salida, los errores posibles y los ejemplos de uso. También agregaría pruebas automatizadas y una configuración de CORS por ambientes para facilitar la integración sin abrir el acceso innecesariamente.

## 5. Errores, hallazgos y correcciones

- **¿Qué caso de la verificación falló primero?**  
  En la verificación final no quedó ningún caso fallido: los cinco casos terminaron correctamente. Por eso no atribuyo un fallo específico a esta ejecución.

- **¿Qué aprendiste al corregirlo?**  
  Aprendí que no basta con que la API responda; también se debe comprobar que los datos permanezcan guardados, que las búsquedas sean seguras y que los encabezados CORS sean correctos. La verificación automática permite revisar el contrato completo.

- **¿Qué harías distinto la próxima vez?**  
  Probaría cada endpoint desde el inicio y después volvería a ejecutar todos los casos al integrar un cambio. También revisaría la persistencia después de reiniciar la aplicación para confirmar que los datos no dependan de la memoria.

## 6. Evidencia

- **Commit:** [Agregar el enlace al commit que incluya app.py, el cuaderno ejecutado y esta bitácora]
- **Cuaderno ejecutado:** https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/laboratorios/sesion30/sesion30_laboratorio.ipynb
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion30.html

---
**Firma digital:** Orlando-01-hub
