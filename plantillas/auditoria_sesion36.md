# Bitácora de la Sesión 36 — Arquitectura Single Page Application (SPA) Ligera

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
**Estudiante:** Orlando Tec Ciau  
**Matrícula:** 23531101  
**Track:** Python / FastAPI  
**Fecha:** 09/12/2026

---

## 1. Resultado al que llegué

**Resultado obtenido:**

Implementé una SPA ligera para una biblioteca digital utilizando HTML5 y JavaScript nativo. La aplicación utiliza rutas mediante hash para mostrar la lista de libros, consultar el detalle de un libro y presentar una vista 404 cuando la ruta no existe. El contenido se actualiza dentro del elemento `#app` sin recargar el documento.

**Salida de la celda de verificación:**

```text
✅ El ruteador escucha el hash y renderiza vistas
✅ La página contiene el contenedor y los enlaces
------------------------------------------------------------------------------
RESULTADO: 2/2 comprobaciones correctas. ¡Resultado logrado!
```

Los archivos implementados fueron `index.html` y `router.js`. El cuaderno registra la ejecución del verificador con las dos comprobaciones correctas.

## 2. Criterios de aceptación

- [x] El ruteador escucha el hash y renderiza vistas.
- [x] La página contiene el contenedor y los enlaces.

**Resultado:** 2/2 comprobaciones correctas.

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | HTML5 y JavaScript nativo para la SPA; Google Colab como entorno de trabajo. Se generaron los archivos `index.html` y `router.js`. La preparación del entorno utilizó Python 3.13.18 para ejecutar el motor de verificación. No se utilizó un framework de frontend. |
| **Rol** | Actuar como desarrollador web especializado en arquitectura SPA y navegación mediante rutas hash. |
| **Especificación** | Implementar un ruteador que escuche `hashchange`, lea `location.hash`, muestre la lista en `#/libros`, el detalle en `#/libros/{id}` y una vista 404 para rutas desconocidas. Las vistas deben renderizarse dentro de `#app` sin recargar el documento. |
| **Output** | Entregar el código completo de `index.html` y `router.js`, con enlaces de navegación, función `renderRoute()`, llamada `fetch()` y manejo de rutas y errores. |

### Prompt que utilicé

```text
Actúa como desarrollador web especializado en JavaScript y arquitectura SPA. Implementa una aplicación de biblioteca digital utilizando HTML5 y JavaScript nativo. Crea los archivos index.html y router.js. El ruteador debe escuchar el evento hashchange, leer location.hash, mostrar una lista de libros en #/libros, mostrar el detalle de un libro mediante su identificador en #/libros/{id} y presentar una vista 404 para rutas desconocidas. Renderiza las vistas dentro de #app sin recargar el documento. Incluye la función renderRoute(), una llamada fetch() y manejo de errores. Entrega el código completo y organizado.
```

## 4. Decisiones de diseño

**¿Qué estructura elegiste y por qué?**

Elegí organizar los libros en un arreglo de objetos, porque permite mantener juntos el identificador, título y autor de cada libro. También utilicé la función `renderRoute()` para identificar la ruta actual y actualizar únicamente el contenido de `#app`. Agregué enlaces para consultar los detalles y regresar a la lista.

**¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?**

En esta actividad no desarrollé una API propia, por lo que no hubo validaciones en el borde de una API ni códigos HTTP que implementar. La validación se realizó en el ruteador: comprobé el formato de la ruta y que el identificador correspondiera a un libro existente. La lógica de la aplicación busca el libro y decide si muestra sus datos o una vista 404. La llamada `fetch()` contempla el resultado y un manejo alternativo mediante `catch()`.

**¿Qué cambiarías si mañana otro equipo consumiera tu API?**

Separaría los datos de los libros del código del ruteador y publicaría una API con rutas documentadas para consultar la lista y los detalles. También definiría respuestas de error consistentes para que otro equipo pudiera consumir la información sin depender de los datos escritos directamente en JavaScript.

## 5. Errores, hallazgos y correcciones

**¿Qué caso de la verificación falló primero?**

En la primera ejecución falló el criterio del ruteador y el resultado fue 1/2. El verificador no encontró los patrones requeridos para la función `renderRoute()` y la llamada `fetch()`, aunque ya existía la lógica básica de navegación.

**¿Qué aprendiste al corregirlo?**

Aprendí que no basta con que la navegación parezca funcionar; también es necesario cumplir los criterios definidos en el contrato. Ajusté el código para utilizar explícitamente `renderRoute()`, escuchar `hashchange` e incorporar `fetch()` con manejo de errores. Después de la corrección, el verificador mostró 2/2 comprobaciones correctas.

**¿Qué harías distinto la próxima vez?**

Revisaría desde el inicio todos los criterios de aceptación y probaría las rutas de lista, detalle y 404. También separaría con mayor claridad los datos, el ruteador y las vistas para facilitar el mantenimiento.

## 6. Evidencia

- **Commit:** Se registrará en el historial de GitHub al guardar esta bitácora.
- **Cuaderno ejecutado:** [Copia_de_sesion36_laboratorio.ipynb](https://github.com/Orlando-01-hub/tecnm-desarrollo-web/blob/main/auditorias/Copia_de_sesion36_laboratorio.ipynb).
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion36.html

**Capturas que deben anexarse como evidencia visual:**

1. Ruta `#/libros`: lista de libros.
2. Ruta `#/libros/1`: detalle del libro 1.
3. Ruta `#/no-existe`: vista 404.
4. Celda de verificación con resultado 2/2.

---

**Firma digital:** Orlando-01-hub
