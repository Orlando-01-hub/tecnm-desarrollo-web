# Decisiones del proyecto

**Equipo:** [Orlando]  [Amanda]  [Eunice] 

**Dominio:** [Categoría → Gasto]

> Una página por hito. No es un diario: es el registro de las decisiones que explican **por qué** el proyecto es como es.

---

## Hito 1 · Contrato y mock

**Fecha:** [03/12/2026]  
**Tag:** `v0.1-hito1`

- **Qué construí:** [Una API RESTful con FastAPI que gestiona dos entidades relacionadas: Categoría y Gasto, con validaciones Pydantic, almacenamiento en memoria, documentación OpenAPI y 8 pruebas automatizadas.]
- **Decisión de diseño:** [Separé los modelos en entrada y salida usando DTOs de Pydantic para validar datos antes de que lleguen a la lógica de negocio. Usé almacenamiento en memoria simple para mantener el enfoque en el contrato de la API.]
- **Alternativa descartada:** [No usé una base de datos real ni archivos JSON porque el Hito 1 pide concentrarse en el contrato y las validaciones, no en persistencia. Hubiera agregado complejidad innecesaria en esta etapa.o]
- **Trade-off aceptado:** [Los datos se pierden al reiniciar el servidor a cambio de mantener el código simple, rápido de implementar y sin dependencias externas. Se solucionará en el Hito 3 con una base de datos.]
- **Qué falta para el Hito 2:** [Sistema de autenticación con usuarios reales, separación del código en capas de aplicación, y manejo de permisos por usuario.e]

---

## Hito 2 · Capas y seguridad

**Fecha:** [DD/MM/AAAA]  
**Tag:** `v0.2-hito2`

- **Qué construí:** [resumen]
- **Decisión de diseño:** [por ejemplo, inyectar el repositorio con Depends]
- **Alternativa descartada:** [ ]
- **Trade-off aceptado:** [ ]
- **Qué falta para el Hito 3:** [ ]

---

## Hito 3 · Persistencia y OWASP

**Fecha:** [DD/MM/AAAA]  
**Tag:** `v0.3-hito3`

- **Qué construí:** [resumen]
- **Decisión de diseño:** [esquema, transacción, migración]
- **Alternativa descartada:** [ ]
- **Trade-off aceptado:** [ ]
- **Qué falta para el Hito 4:** [ ]

---

## Hito 4 · Producto

**Fecha:** [DD/MM/AAAA]  
**Tag:** `v1.0-final`

- **Qué construí:** [resumen]
- **Decisión de diseño:** [SPA, Dockerfile, demo]
- **Alternativa descartada:** [ ]
- **Trade-off aceptado:** [ ]
- **Qué haría con una semana más:** [sin implementarlo]

---

## Uso de IA

| Hito | Consulta | Qué acepté | Qué corregí |
| :--- | :--- | :--- | :--- |
| 1 | [✅] | [✅] | [✅] |
| 2 | [ ] | [ ] | [ ] |
| 3 | [ ] | [ ] | [ ] |
| 4 | [ ] | [ ] | [ ] |
