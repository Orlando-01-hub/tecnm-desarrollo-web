# Bitácora de la Sesión 35 — Renderizado Dinámico del DOM y Estado del Cliente

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** Orlando Tec Ciau  
**Matrícula:** 23531101  
**Track:** Python/FastAPI  
**Fecha:** 08/12/2026

---

## 1. Resultado al que llegué

**Objetivo:** Crear una lista reactiva de libros cuyo contenido se controle desde un estado en JavaScript. Al presionar el botón **Eliminar**, el libro se elimina del estado y la lista se vuelve a dibujar sin recargar la página.

La solución utiliza un arreglo de libros como estado, una función `render()` para construir la lista y un evento delegado para detectar los clics en los botones.

**Salida esperada de la verificación al ejecutar el cuaderno:**

```text
✅ Hay estado, render y eventos
✅ La página carga el renderizador
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!
```

> Importante: esta es la salida esperada según los criterios del cuaderno. Debo ejecutar la celda de verificación en Colab para confirmar y conservar la evidencia real.

## 2. Criterios de aceptación

- [x] Hay un estado de JavaScript que contiene los libros.
- [x] Existe una función `render()` que reconstruye la lista.
- [x] La lista se muestra dentro del elemento `#lista`.
- [x] El botón Eliminar actualiza el estado y vuelve a renderizar.
- [x] La página carga el archivo `app.js` desde `index.html`.
- [x] La eliminación ocurre sin recargar la página.

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | HTML5 y JavaScript moderno (ES6), ejecutados en el navegador y preparados desde Google Colab. |
| **Rol** | Desarrollador frontend especializado en manipulación del DOM, estado del cliente y eventos de JavaScript. |
| **Especificación** | Crear una lista de libros en un arreglo de estado; renderizar cada libro dentro de `#lista`; agregar un botón Eliminar por elemento; al hacer clic, filtrar el libro por su identificador y volver a ejecutar `render()`, sin recargar la página. |
| **Output** | Los archivos `index.html` y `app.js`, con una lista dinámica y eliminación reactiva. |

### Prompt que utilicé

```text
Actúa como desarrollador frontend experto en JavaScript y manipulación del DOM.
Crea una lista reactiva de libros usando un arreglo como estado. Implementa
una función render() que dibuje los libros dentro del elemento #lista y agrega
un botón Eliminar para cada libro. Al hacer clic, actualiza primero el estado
filtrando el libro por su id y después vuelve a renderizar la lista. Utiliza
addEventListener y querySelector, evita recargar la página y entrega el código
completo de index.html y app.js.
```

## 4. Decisiones de diseño

- Utilicé un arreglo llamado `estado.libros` como fuente única de información para la interfaz.
- Asigné un identificador a cada libro para poder eliminar el registro correcto.
- Separé la lógica de presentación en la función `render()`; así, cada cambio del estado se refleja al volver a dibujar la lista.
- Utilicé delegación de eventos en el contenedor `#lista`, de modo que los botones creados dinámicamente también puedan responder a los clics.
- Después de eliminar un libro, actualicé el estado y ejecuté nuevamente `render()`. No manipulé solamente el elemento visual, porque eso permitiría que reapareciera en el siguiente renderizado.

## 5. Errores, hallazgos y correcciones

- El punto más importante fue comprender que eliminar un elemento del DOM no es suficiente: también debe eliminarse del arreglo que mantiene el estado.
- La corrección consiste en filtrar el arreglo por el identificador del libro y después volver a renderizar.
- Aprendí que el estado debe ser la fuente de verdad y que el DOM debe representar ese estado.
- La verificación revisa que existan el estado, la función de renderizado, la creación o inserción de elementos, los eventos y el selector de la lista. Si alguna comprobación falla, debo revisar esos elementos antes de volver a ejecutarla.

## 6. Evidencia

- **Commit:** Se agregará al confirmar esta bitácora en el repositorio.
- **Cuaderno ejecutado en mi fork:** [sesion35_laboratorio.ipynb](https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/auditorias/sesion35_laboratorio.ipynb)
- **Cuaderno original del curso:** [Sesión 35 — Laboratorio](https://github.com/ijmarquezl/tecnm-desarrollo-web/blob/main/laboratorios/sesion35/sesion35_laboratorio.ipynb)
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion35.html

---

**Firma digital:** Orlando-01-hub
