# Bitácora de la Sesión 40 — Hito 4: Demostración API Full-Stack en Producción con SPA

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** Orlando Tec Ciau  
**Matrícula:** 23531101  
**Track:** Python / FastAPI  
**Fecha:** 10/12/2026

---

## 1. Resultado al que llegué

**Resultado:** Se integró una API de biblioteca con persistencia SQLite, autenticación mediante JWT, autorización por roles, configuración CORS y un cliente SPA desarrollado con HTML y JavaScript.

La API implementa los endpoints `/health`, `/api/libros`, `/api/token`, `/api/perfil` y `/api/admin/panel`. El cliente utiliza `fetch()` para consultar el catálogo, registrar libros, iniciar sesión y solicitar información protegida.

**Salida de la celda de verificación HTTP registrada en el cuaderno:**

```text
VERIFICACIÓN DEL RESULTADO · 9 casos · app.py
✅ 01. El sistema está sano
✅ 02. Se crea un libro persistente
✅ 03. El libro se lista
✅ 04. El usuario se autentica
✅ 05. El usuario consulta su perfil
✅ 06. El usuario no entra al panel admin
✅ 07. El administrador sí entra
✅ 08. El administrador consulta el panel
✅ 09. CORS autoriza al cliente

RESULTADO: 9/9 casos correctos. ¡Resultado logrado!
```

**Comprobación de los archivos SPA registrada en el cuaderno:**

```text
✅ Cliente SPA presente
✅ El cliente consume la API

RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!
```

En total, el cuaderno conserva evidencia de **11 comprobaciones correctas: 9 pruebas HTTP y 2 comprobaciones del cliente SPA**.

## 2. Criterios de aceptación

- [x] El sistema está sano → HTTP 200
- [x] Se crea un libro persistente → HTTP 201
- [x] El libro se lista → HTTP 200
- [x] El usuario se autentica → HTTP 200
- [x] El usuario consulta su perfil → HTTP 200
- [x] El usuario no entra al panel admin → HTTP 403
- [x] El administrador sí entra → HTTP 200
- [x] El administrador consulta el panel → HTTP 200
- [x] CORS autoriza al cliente → HTTP 200
- [x] Cliente SPA presente
- [x] El cliente consume la API

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Python 3.13.18, FastAPI, SQLAlchemy y SQLite. Entorno de ejecución Google Colab con las dependencias indicadas en la actividad. |
| **Rol** | Desarrollador backend y full-stack especializado en FastAPI, persistencia, autenticación JWT, autorización por roles y JavaScript. |
| **Especificación** | Crear `app.py`, `index.html` y `app.js`. Implementar `GET /health`; creación y listado de libros; login con JWT; consulta de perfil; panel administrativo protegido por roles; y CORS para `https://app.ejemplo.com`. Usar los usuarios de prueba ana/secreta (user) y admin/admin123 (admin). |
| **Output** | API funcional con persistencia SQLite, respuestas HTTP conforme al contrato, cliente SPA que consuma la API mediante `fetch` y pruebas automatizadas aprobadas. |

### Prompt que utilicé

La siguiente redacción resume el contrato aplicado en la implementación del cuaderno:

```text
Actúa como desarrollador backend y full-stack especializado en Python y FastAPI.
Integra una API de biblioteca con SQLite y SQLAlchemy, autenticación JWT,
roles user y admin, configuración CORS y un cliente SPA con HTML y JavaScript.

Crea app.py, index.html y app.js. Implementa GET /health, POST y GET
/api/libros, POST /api/token, GET /api/perfil y GET /api/admin/panel.
Utiliza las credenciales de prueba ana/secreta y admin/admin123.
El usuario normal debe recibir 403 al consultar el panel administrativo
y el administrador debe recibir 200. Autoriza por CORS el origen
https://app.ejemplo.com. El cliente debe consumir la API mediante fetch.
Comprueba el resultado con el verificador de la actividad.
```

## 4. Decisiones de diseño

- Organicé la solución en tres archivos: `app.py` para la API, `index.html` para la estructura de la interfaz y `app.js` para las operaciones del cliente.
- Utilicé SQLAlchemy con SQLite para guardar los libros y consultarlos desde la base de datos.
- Separé la autenticación de la autorización: el login genera un token JWT y las rutas protegidas verifican la identidad y el rol.
- Configuré CORS para permitir el origen indicado por el contrato, en lugar de aceptar cualquier origen.
- Dividí el JavaScript en funciones independientes para listar y registrar libros, iniciar sesión, consultar el perfil y solicitar el panel administrativo.

## 5. Errores, hallazgos y correcciones

En la ejecución guardada del cuaderno no quedó registrado ningún caso fallido: las nueve pruebas HTTP y las dos comprobaciones del cliente SPA terminaron correctamente.

El principal hallazgo fue que no basta con comprobar que la API responda. También es necesario verificar los permisos de cada rol, la persistencia de los datos, los encabezados CORS y que los archivos del cliente realmente utilicen `fetch` para consumir los endpoints.

La actividad me permitió comprobar la integración de todos esos componentes mediante el verificador y distinguir entre las pruebas de comportamiento HTTP y las comprobaciones de presencia y consumo del cliente SPA.

## 6. Evidencia

- **Commit de esta bitácora:** se registra al publicar el archivo en GitHub.
- **Cuaderno ejecutado:** [Copia_de_sesion40_laboratorio.ipynb](https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/auditorias/Copia_de_sesion40_laboratorio.ipynb)
- **Bitácora:** `auditorias/auditoria_sesion40.md`
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion40.html

---

**Firma digital:** Orlando-01-hub
