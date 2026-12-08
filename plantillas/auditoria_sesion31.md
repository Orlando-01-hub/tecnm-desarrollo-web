# Bitácora de la Sesión 31 — Contenedorización Básica con Docker y Dockerfiles

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** [Orlando Tec Ciua]  
**Matrícula:** [23531101]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [05/12/2026]

---

## 1. Resultado al que llegué

**Resultado esperado:** Tu imagen se construirá y ejecutará así
>
✅ Dockerfile reproducible y sin secretos
✅ Usuario sin privilegios y arranque con uvicorn
✅ Contexto de construcción limpio
✅ Dependencias declaradas

------------------------------------------------------------------------------

RESULTADO: 4/4 comprobaciones correctas.

¡Resultado logrado!

```text
[Pega aquí la salida de la verificación]
```

## 2. Criterios de aceptación

- [ x ] Dockerfile reproducible y sin secretos
- [ x ] Usuario sin privilegios y arranque con uvicorn
- [ x ] Contexto de construcción limpio
- [ x ] Dependencias declaradas

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | [Estoy trabajando con Python 3.11 y FastAPI. Necesito preparar mi API de libros para ejecutarse mediante Docker.] |
| **Rol** | [Actuar como desarrollador backend especializado en Docker, Python y seguridad de aplicaciones.] |
| **Especificación** | [Rutas, entradas, salidas, validaciones y códigos HTTP] |
| **Output** | [
Entregar los archivos requirements.txt, Dockerfile y .dockerignore, correctamente configurados y listos para su verificación.] |

### Prompt que utilicé

```text
[Actúa como desarrollador backend especializado en
Python, FastAPI y Docker.

Ayúdame a preparar mi API de libros para ejecutarse
en un contenedor Docker.

Necesito crear requirements.txt, Dockerfile y
.dockerignore.

Utiliza una imagen fija de Python slim, instala
las dependencias antes de copiar el código,
crea un usuario sin privilegios llamado appuser,
expone el puerto 8000 y configura Uvicorn
como comando de inicio.

Excluye .git, __pycache__ y .env del contexto
de construcción.

El resultado debe ser reproducible y seguro.]
```

## 4. Decisiones de diseño

- ¿Qué estructura elegiste y por qué?
- Elegí separar las dependencias en requirements.txt, utilizar un Dockerfile para construir la imagen y un .dockerignore para excluir archivos innecesarios. Esta organización facilita el mantenimiento y permite aprovechar la caché de Docker.
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
- En esta actividad me enfoqué en la configuración del entorno del contenedor: dependencias, usuario de ejecución, puerto y comando de inicio. La lógica de negocio de mi API de libros permanece en la aplicación FastAPI.
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?
- Documentaría mejor las instrucciones de instalación y ejecución, fijaría las versiones de las dependencias y agregaría pruebas para comprobar que el contenedor funciona correctamente en diferentes entornos.

> 

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
- Ninguno de los cuatro casos falló en la verificación final. Todos aparecieron en verde y obtuve un resultado de 4/4.
- ¿Qué aprendiste al corregirlo?
- Aprendí que el orden de las instrucciones del Dockerfile es importante, porque primero deben instalarse las dependencias y después copiarse los archivos de la aplicación. También comprendí la importancia de utilizar un usuario sin privilegios y excluir archivos sensibles mediante .dockerignore.
- ¿Qué harías distinto la próxima vez?
- Revisaría la sintaxis completa del Dockerfile y realizaría una construcción y ejecución real de la imagen para comprobar que la API funciona dentro del contenedor, además de pasar la verificación automática.

> 

## 6. Evidencia

- **Commit:** [enlace al commit]
- **Cuaderno ejecutado:** [https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/auditorias/sesion31_laboratorio.ipynb]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion31.html

---
**Firma digital:** [Usuario de GitHub]
