# Bitácora de la Sesión 32 — Despliegue en la Nube (Render / Codespaces) y Env Vars

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Orlando Tec Ciau]  
**Matrícula:** [23531101]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué

**Resultado esperado:** 
Implementé una configuración centralizada mediante variables de entorno, validando las variables obligatorias y evitando que los datos secretos fueran expuestos por la API.

>
==============================================================================
>
VERIFICACIÓN DEL RESULTADO · 1 casos · app.py

==============================================================================

✅ 01. La configuración no secreta se expone

------------------------------------------------------------------------------

RESULTADO: 1/1 casos correctos. ¡Resultado logrado!

✅ La configuración obligatoria falla rápido

------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!

✅ Variables documentadas

✅ .env fuera del repositorio

------------------------------------------------------------------------------

RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!

```text
[La ruta /api/config responde con HTTP 200 y devuelve únicamente la configuración no sensible:

{
  "entorno": "dev",
  "debug": false
}

La variable SECRET_KEY no se expone en la respuesta de la API. Además, si falta una variable obligatoria, la aplicación genera un error claro y no inicia.]
```

## 2. Criterios de aceptación

- [ x ] La configuración no secreta se expone → HTTP 200
- [ x ] La configuración obligatoria falla rápido
- [ x ] Variables documentadas
- [ x ] .env fuera del repositorio

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | [Estoy trabajando con Python y FastAPI para implementar una configuración segura mediante variables de entorno en una API web.] |
| **Rol** | [La IA asumió el papel de asistente técnico y desarrollador backend especializado en Python, FastAPI y buenas prácticas de seguridad.] |
| **Especificación** | [RCrear config.py para leer DATABASE_URL y SECRET_KEY como variables obligatorias. ENTORNO tendrá el valor predeterminado dev y DEBUG será false. Implementar la ruta GET /api/config con respuesta HTTP 200, sin exponer secretos. Documentar las variables en .env.example y proteger el archivo .env mediante .gitignore.] |
| **Output** | [Obtener los archivos config.py, .env.example, .gitignore y app.py con código funcional, organizado y listo para las pruebas de verificación.] |

### Prompt que utilicé

```text
[Actúa como un desarrollador backend experto en Python y FastAPI.

Necesito implementar una configuración centralizada y segura mediante
variables de entorno.

Crea los archivos config.py, app.py, .env.example y .gitignore.

DATABASE_URL y SECRET_KEY deben ser obligatorias.
ENTORNO debe tener el valor predeterminado dev.
DEBUG debe ser false por defecto.

La aplicación debe fallar rápidamente si falta una variable
obligatoria.

Implementa GET /api/config para devolver únicamente la
configuración no sensible, con HTTP 200.

No expongas SECRET_KEY ni otros datos privados.

Documenta las variables y excluye .env del repositorio.

Entrega el código completo y listo para la verificación automática]
```

## 4. Decisiones de diseño

- Elegí una configuración centralizada mediante la función cargar_config() en config.py, porque permite leer y validar las variables de entorno en un solo lugar.

- Validé las variables obligatorias DATABASE_URL y SECRET_KEY al iniciar la aplicación. Si falta alguna, se genera un error RuntimeError.

- En la ruta /api/config únicamente expuse entorno y debug, dejando fuera la información confidencial.

- Utilicé .env.example para documentar las variables de configuración y .gitignore para evitar subir el archivo .env al repositorio.

- Si otro equipo consumiera mi API, agregaría documentación más detallada de las respuestas, ejemplos de configuración para producción y una política clara de manejo de secretos.

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
En el resultado final del cuaderno no se reportaron casos fallidos. Todas las comprobaciones terminaron correctamente.
- ¿Qué aprendiste al corregirlo?
Aprendí que no basta con leer las variables de entorno; también es necesario validar las obligatorias antes de iniciar la aplicación. Comprendí la importancia de no exponer SECRET_KEY en las respuestas de la API.
- ¿Qué harías distinto la próxima vez?
Organizaría la configuración desde el inicio, documentaría cada variable y revisaría el archivo .gitignore antes de ejecutar las pruebas. También probaría desde el principio qué ocurre cuando faltan variables obligatorias.

> 

## 6. Evidencia

- **Commit:** [[enlace al commit](https://github.com/Orlando-01-hub/tecnm-desarrollo-web/commits/main/)]
- **Cuaderno ejecutado:** [[enlace al cuaderno en tu fork](https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/auditorias/sesion32_laboratorio.ipynb)]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion32.html

---
**Firma digital:** [@Orlando-01-hub]
