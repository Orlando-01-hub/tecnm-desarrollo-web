# Bitácora de la Sesión 33 — Servidores ASGI / WSGI en Producción (Uvicorn / Nginx)

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** Orlando Tec Ciau  
**Matrícula:** 23531101  
**Track:** Python/FastAPI  
**Fecha:** 08/12/2026

---

## 1. Resultado al que llegué

**Resultado obtenido:** Configuré los archivos `gunicorn_conf.py`, `nginx.conf` y `start.sh` para preparar el despliegue de una aplicación FastAPI en producción, con Nginx como proxy inverso y Gunicorn utilizando workers Uvicorn.

Salida de la verificación:

```text
✅ Gunicorn usa la fórmula de workers
✅ Nginx hace proxy y limita el cuerpo
✅ Arranque de producción sin reload
------------------------------------------------------------------------------
RESULTADO: 3/3 comprobaciones correctas. ¡Resultado logrado!

✅ La fórmula de workers es la esperada
------------------------------------------------------------------------------
RESULTADO: 1/1 comprobaciones correctas. ¡Resultado logrado!
```

La fórmula configurada fue `workers = 2 * multiprocessing.cpu_count() + 1`. Gunicorn utiliza `uvicorn.workers.UvicornWorker`, Nginx escucha en el puerto 80, reenvía las peticiones hacia `127.0.0.1:8000`, activa gzip y limita el tamaño del cuerpo. El script de arranque usa Gunicorn sin `--reload`.

## 2. Criterios de aceptación

- [x] Gunicorn usa la fórmula de workers.
- [x] Nginx hace proxy y limita el cuerpo.
- [x] Arranque de producción sin reload.
- [x] La fórmula de workers es la esperada.

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | Estoy trabajando con Python 3.13.18, FastAPI y Google Colab para preparar la configuración de servidores de una API web en producción. |
| **Rol** | La IA asumió el papel de desarrollador backend especializado en despliegue de aplicaciones web, servidores ASGI/WSGI, Gunicorn, Uvicorn y Nginx. |
| **Especificación** | Configurar Gunicorn con la fórmula 2 * CPU + 1 y UvicornWorker; escribir nginx.conf con proxy_pass, gzip, puerto 80 y límite del cuerpo; crear start.sh para iniciar la aplicación sin --reload. |
| **Output** | Entregar los archivos gunicorn_conf.py, nginx.conf y start.sh completos, organizados y listos para la verificación automática. |

### Prompt que utilicé

```text
Actúa como desarrollador backend especializado en Python, FastAPI
y despliegue de aplicaciones web en producción.

Ayúdame a crear los archivos gunicorn_conf.py, nginx.conf y start.sh.

Configura Gunicorn con workers = 2 * multiprocessing.cpu_count() + 1
y utiliza uvicorn.workers.UvicornWorker.

Configura Nginx como proxy inverso hacia 127.0.0.1:8000,
escuchando en el puerto 80, activando gzip y limitando
el tamaño del cuerpo de las peticiones.

El script start.sh debe iniciar la aplicación con Gunicorn
y no debe usar --reload.

Entrega el código completo y compatible con las comprobaciones
del laboratorio.
```

## 4. Decisiones de diseño

- Elegí la arquitectura Nginx → Gunicorn → Uvicorn porque Nginx recibe y distribuye las peticiones, Gunicorn administra los procesos y Uvicorn ejecuta la aplicación ASGI.
- Configuré el número de workers en función de los CPU disponibles, usando la fórmula 2 * CPU + 1.
- En Nginx establecí el límite de cuerpo de 10 MB, habilité gzip y agregué encabezados como X-Real-IP y X-Forwarded-For para conservar información de la petición.
- Definí un tiempo de espera de 120 segundos en Gunicorn.
- Para otro equipo consumidor, agregaría documentación de la arquitectura, instrucciones de despliegue y parámetros configurables para ajustar los recursos según la carga.

## 5. Errores, hallazgos y correcciones

- **¿Qué caso de la verificación falló primero?** En la ejecución final no se reportaron casos fallidos; todas las comprobaciones resultaron correctas.
- **¿Qué aprendiste al corregirlo?** Aprendí cómo se conectan Nginx, Gunicorn y Uvicorn. También comprendí que la configuración de producción debe utilizar workers y evitar el modo `--reload`, reservado para desarrollo.
- **¿Qué harías distinto la próxima vez?** Revisaría cada archivo por separado y ejecutaría las verificaciones después de cada cambio, para detectar errores de configuración más pronto.

## 6. Evidencia

- **Commit:** [Commit de la bitácora Sesión 33](https://github.com/Orlando-01-hub/tecnm-desarrollo-web/commits/main/)
- **Cuaderno ejecutado:** https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/auditorias/sesion33_laboratorio.ipynb
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion33.html

---

**Firma digital:** `@Orlando-01-hub`
