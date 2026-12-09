# Bitácora de la Sesión 37 — Pruebas Automatizadas E2E con Postman / Newman CLI

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** Orlando Tec Ciau  
**Matrícula:** 23531101  
**Track:** Python / FastAPI  
**Fecha:** 09/12/2026

---

## 1. Resultado al que llegué

**Resultado esperado:** Crear una colección Postman v2.1 con cinco peticiones ordenadas para probar el flujo de registro, autenticación, creación y consulta de libros y consulta del perfil.

La colección utiliza variables de entorno para la URL base, el usuario, la contraseña, el token y el identificador del libro. El login guarda el token mediante `pm.environment.set('token', data.access_token)`, y las peticiones protegidas lo envían en el encabezado `Authorization: Bearer {{token}}`.

**Salida de la celda de verificación:**

```text
✅ La colección tiene aserciones y variables
✅ El entorno define la URL base
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!

✅ La colección tiene al menos cinco peticiones
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!
```

**Resultado total:** 3/3 comprobaciones correctas. Los archivos `coleccion.json` y `entorno.json` cumplen los criterios revisados por el cuaderno.

## 2. Criterios de aceptación

- [x] La colección tiene aserciones y variables.
- [x] El entorno define la URL base.
- [x] La colección tiene al menos cinco peticiones.

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Python 3.13.18, FastAPI y pruebas automatizadas mediante Postman y Newman CLI. Se trabaja con archivos JSON y una API local. |
| **Rol** | Actuar como ingeniero de pruebas de software especializado en automatización de pruebas E2E y validación de API REST. |
| **Especificación** | Crear una colección Postman v2.1 con cinco peticiones ordenadas: registro, login, creación de libro, listado de libros y consulta de perfil. Guardar el token con `pm.environment.set`, utilizar `{{token}}` en las peticiones protegidas y comprobar códigos HTTP y contenido JSON. |
| **Output** | Entregar `coleccion.json` y `entorno.json`, con aserciones automatizadas, variables de entorno y compatibilidad con Newman CLI. |

### Prompt que utilicé

El cuaderno no conserva un prompt literal; esta es la formulación que resume el contrato aplicado:

```text
Actúa como ingeniero de pruebas de software especializado en Postman y Newman.
Crea una colección Postman v2.1 con cinco solicitudes en orden:
registro, login, creación de libro, listado de libros y consulta de perfil.
Configura un entorno con base_url, usuario_e2e, password, token y libro_id.
Genera un usuario único en cada ejecución, guarda el access_token después
del login y úsalo como Bearer token en las solicitudes protegidas.
Incluye aserciones para validar los códigos HTTP y los datos del JSON.
Entrega los archivos coleccion.json y entorno.json.
```

## 4. Decisiones de diseño

- Organicé las cinco solicitudes en el orden en que ocurre el flujo de uso: registro, login, creación, listado y perfil. Así, cada paso prepara los datos que necesita el siguiente.
- Generé un nombre de usuario único con `Date.now()` para evitar conflictos cuando se repiten las pruebas.
- Guardé el token de acceso en la variable de entorno `token` después del login y lo reutilicé como encabezado Bearer en las solicitudes protegidas.
- Guardé el identificador del libro creado en `libro_id` para comprobar que el registro aparezca posteriormente en el listado.
- Separé la dirección de la API y los datos variables en `entorno.json), lo que facilita cambiar de entorno sin modificar cada petición.
- En el borde de la API validé los códigos HTTP y la estructura y contenido de las respuestas JSON. Las operaciones de registro, autenticación y gestión de libros corresponden al comportamiento de la API.

Si otro equipo consumiera la API, documentaría las variables necesarias, los requisitos de autenticación, los formatos de solicitud y respuesta y los posibles códigos de error.

## 5. Errores, hallazgos y correcciones

- **¿Qué caso de la verificación falló primero?** En la salida guardada del cuaderno no aparece ningún caso fallido: las tres comprobaciones terminaron correctamente. Por eso no atribuyo un fallo específico que no esté registrado.
- **¿Qué aprendiste al corregirlo?** Aprendí que no basta con tener cinco solicitudes; también se necesitan aserciones, variables correctamente configuradas y una URL base definida. Además, el token debe guardarse y reutilizarse para que el flujo autenticado pueda continuar.
- **¿Qué harías distinto la próxima vez?** Ejecutaría la colección también con Newman contra la API activa y conservaría la salida de consola o un reporte como evidencia adicional. Así comprobaría no solo la estructura de los archivos, sino el comportamiento real de las cinco solicitudes de principio a fin.

**Hallazgo principal:** La verificación del cuaderno revisó la estructura de la colección, la presencia de aserciones y variables, la URL base y el mínimo de cinco peticiones. La salida disponible acredita 3/3 comprobaciones correctas; no muestra una ejecución real de Newman ni permite afirmar un resultado de cinco solicitudes sin fallos.

## 6. Evidencia

- **Commit:** Se registra al publicar esta bitácora en el repositorio.
- **Cuaderno ejecutado:** [Copia_de_sesion37_laboratorio.ipynb](https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/auditorias/Copia_de_sesion37_laboratorio.ipynb)
- **Bitácora:** [auditoria_sesion37.md](https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/auditorias/auditoria_sesion37.md)
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion37.html

---

**Firma digital:** `Orlando-01-hub`  
**Commit message:** `Finalizado_sesion37`
