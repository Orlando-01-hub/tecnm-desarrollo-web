# Bitácora de la Sesión 29 — Protección Anti-CSRF y Cookies HttpOnly / SameSite

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Orlando Tec Ciau]  
**Matrícula:** [23531101]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [04/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Implementar una API que proteja las sesiones mediante cookies HttpOnly, SameSite y validación de tokens CSRF.

**Primera verificación:** 3 de 4 casos correctos. El logout con token devolvía HTTP None en lugar de HTTP 204.

**Corrección:**: Se estableció explícitamente el código de estado 204 en la respuesta del logout.

**Salida final:**: Pegar aquí el resultado actualizado del verificador después de ejecutar nuevamente las pruebas.

> El login emite una cookie HttpOnly y SameSite → HTTP 200.

El logout sin token se rechaza → HTTP 403.

El token CSRF se obtiene → HTTP 200.

El logout con token funciona → HTTP 204.

```text

[PRIFICACIÓN DEL RESULTADO · 4 casos · app.py

==============================================================================
✅ 01. El login emite una cookie HttpOnly y SameSite
✅ 02. El logout sin token se rechaza
✅ 03. El token CSRF se obtiene
✅ 04. El logout con token funciona
------------------------------------------------------------------------------
RESULTADO: 4/4 casos correctos. ¡Resultado logrado!]
```

## 2. Criterios de aceptación

- [ ] El login emite una cookie HttpOnly y SameSite → HTTP 200
- [ ] El logout sin token se rechaza → HTTP 403
- [ ] El token CSRF se obtiene → HTTP 200
- [ ] El logout con token funciona → HTTP 204

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | [Python y FastAPI en Google Colab.] |
| **Rol** | [La IA actuó como desarrollador backend experto en seguridad web.] |
| **Especificación** | [Crear login, obtener token CSRF y cerrar sesión validando cookies y tokens.] |
| **Output** | [Código completo de app.py, comentado y listo para ejecutar, con cuatro pruebas correctas.] |

### Prompt que utilicé

```text
[Ayúdame a crear una API con FastAPI para proteger las sesiones
contra ataques CSRF. Necesito login con cookies HttpOnly y
SameSite=Lax, una ruta para obtener el token CSRF y un logout
que rechace tokens incorrectos con HTTP 403 y acepte los
correctos con HTTP 204. Dame el código completo de app.py.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué? R.-  Elegí separar las funciones de login, token CSRF y logout para mantener el código organizado.
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio? R.- Validé las credenciales, la cookie y el token CSRF. La lógica de negocio se encargó de crear y eliminar las sesiones.
- ¿Qué cambiarías si mañana otro equipo consumiera tu API? R.- Agregaría documentación, una base de datos y pruebas adicionales para facilitar su integración.

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero? R.- El cuarto caso, porque el logout no devolvía HTTP 204.
- ¿Qué aprendiste al corregirlo? R.- Aprendí que es importante establecer correctamente el código de respuesta HTTP.
- ¿Qué harías distinto la próxima vez? R.- Revisaría cada respuesta de la API y ejecutaría las pruebas antes de entregar.

> 

## 6. Evidencia

- **Commit:** [https://github.com/Orlando-01-hub/tecnm-desarrollo-web/commit/59e20df1aff4af93e67f0ce9ceea61fdbc9cf1f0]
- **Cuaderno ejecutado:** [https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/auditorias/Copia_de_sesion29_laboratorio.ipynb]
- **Bitácora de auditoría:**[https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/auditorias/auditorias_sesion29.md]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion29.html

---
**Firma digital:** [Orlando-01-hub]
