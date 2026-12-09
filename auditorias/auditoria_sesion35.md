# Bitácora de la Sesión 35 — Renderizado Dinámico del DOM y Estado del Cliente

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** Orlando Tec Ciau  
**Matrícula:** 23531101  
**Track:** Python/FastAPI (entorno de preparación del cuaderno; solución frontend con HTML5 y JavaScript)  
**Fecha:** 08/12/2026

---

## 1. Resultado al que llegué

**Objetivo:** Implementar una lista reactiva de libros cuyo contenido se administra desde un objeto de estado en JavaScript. Al presionar el botón **Eliminar**, el libro se elimina del estado y la lista se vuelve a renderizar sin recargar la página.

La solución se desarrolló en los archivos `index.html` y `app.js`. El estado contiene los libros **Rayuela** y **Cien años de soledad**. La función `render()` reconstruye el contenido de `#lista` a partir de `estado.libros`. Para eliminar un libro se utiliza su identificador, se actualiza el arreglo con `filter()` y después se ejecuta nuevamente `render()`.

**Resultado de la celda de verificación registrada en el cuaderno:**

```text
✅ Hay estado, render y eventos
✅ La página carga el renderizador
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!
```

## 2. Criterios de aceptación

- [x] Hay estado, render y eventos.
- [x] La página carga el renderizador desde `app.js`.
- [x] El estado contiene los libros.
- [x] La función `render()` reconstruye la lista dentro de `#lista`.
- [x] El botón Eliminar actualiza el estado y vuelve a renderizar.
- [x] La actualización se realiza sin recargar la página.

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | HTML5 y JavaScript moderno (ES6), ejecutados en el navegador. Google Colab se utilizó para preparar los archivos y ejecutar la verificación. No se requiere un framework frontend. |
| **Rol** | Desarrollador frontend especializado en JavaScript, manipulación del DOM, estado del cliente y manejo de eventos. |
| **Especificación** | Crear `index.html` y `app.js`; definir un objeto de estado con dos libros; implementar `render()` para mostrar los libros en `#lista`; agregar un botón Eliminar por libro; al hacer clic, filtrar el estado por identificador y volver a renderizar sin recargar la página. |
| **Output** | Una biblioteca interactiva con los archivos `index.html` y `app.js`, capaz de mostrar y eliminar libros dinámicamente. |

### Prompt que utilicé

```text
Actúa como desarrollador frontend experto en JavaScript y manipulación del DOM.
Crea una lista reactiva de libros usando un objeto de estado con un arreglo.
Implementa una función render() que dibuje los libros dentro del elemento #lista
y agrega un botón Eliminar para cada libro. Al hacer clic, actualiza primero el
estado filtrando el libro por su identificador y después vuelve a renderizar la
lista. Utiliza addEventListener y querySelector. La página no debe recargarse.
Entrega el código completo de index.html y app.js.
```

## 4. Decisiones de diseño

- Utilicé un objeto llamado `estado` con un arreglo `libros` como fuente única de información para la interfaz.
- Asigné un identificador numérico a cada libro para eliminar el elemento correcto.
- Separé la presentación en la función `render()`, que utiliza `innerHTML` para reconstruir la lista a partir del estado.
- Elegí la delegación de eventos en el contenedor `#lista`. Así, un solo `addEventListener` atiende los clics de los botones creados dinámicamente.
- Utilicé `filter()` para actualizar el arreglo y después llamé a `render()`. De esta manera, el DOM siempre representa el estado actual.

## 5. Errores, hallazgos y correcciones

- La verificación terminó correctamente, por lo que no se registraron criterios fallidos en la salida final de 2/2.
- Durante la implementación, el punto que debía cuidar era actualizar primero el estado y después reconstruir el DOM; eliminar únicamente el elemento visual no habría mantenido los datos sincronizados.
- Comprobé que el archivo HTML incluyera `id="lista"` y cargara `app.js), y que el JavaScript contuviera el estado, `render()`, `innerHTML), `addEventListener` y `querySelector`.
- Aprendí que el estado es la fuente de verdad y que el DOM debe reflejarlo. Para una próxima actividad, también probaría la interacción directamente en el navegador y conservaría capturas de cada estado.

## 6. Evidencia del resultado

**Representación de la lista antes de eliminar:**

```html
<ul id="lista">
  <li data-id="1">Rayuela <button>Eliminar</button></li>
  <li data-id="2">Cien años de soledad <button>Eliminar</button></li>
</ul>
```

**Representación de la lista después de eliminar el libro con id 1:**

```html
<ul id="lista">
  <li data-id="2">Cien años de soledad <button>Eliminar</button></li>
</ul>
```

**Evidencia visual:** La salida 2/2 está registrada en el cuaderno. Falta adjuntar las capturas de pantalla reales de la lista antes y después de pulsar **Eliminar**, tal como solicita el entregable.

- **Cuaderno ejecutado en mi fork:** [sesion35_laboratorio.ipynb](https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/auditorias/sesion35_laboratorio.ipynb)
- **Plantilla de referencia:** [plantillas/auditoria_sesion35.md](https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/plantillas/auditoria_sesion35.md)
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion35.html
- **Commit de esta bitácora:** Se registra al guardar este cambio en GitHub.

## 7. Comentario final — Finalizado_sesion35

Finalicé la Sesión 35 con la implementación de una lista reactiva utilizando JavaScript y manipulación del DOM. Aprendí a mantener el estado como fuente de información, utilizar la función `render()` para actualizar la interfaz y manejar eventos para eliminar libros sin recargar la página. La verificación del cuaderno obtuvo **2/2 comprobaciones correctas**. Esta actividad fortaleció mis conocimientos sobre el renderizado dinámico y el estado del cliente.

---

**Estado:** Código integrado en el cuaderno y verificación registrada con 2/2 comprobaciones correctas. Pendiente adjuntar las capturas visuales antes y después de eliminar un libro.

**Firma digital:** Orlando-01-hub

**Comentario de cierre:** `Finalizado_sesion35`
