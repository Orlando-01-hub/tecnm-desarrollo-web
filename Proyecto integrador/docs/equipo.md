# Acuerdo de equipo

**Proyecto:** [**MiGasto — Control de Gastos Personales**]  
**Curso:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Dominio:** [| Categoría → Gasto]  
**Repositorio:** [enlace https://github.com/Orlando-01-hub/tecnm-desarrollo-web]  
**Fecha:** [02/12/2026]

> Este acuerdo se firma antes del Hito 1 y se conserva en `docs/equipo.md`.

---

## 1. Integrantes y roles

| Integrante | Rol principal | Rol secundario | Correo / Teams |
| :--- | :--- | :--- | :--- |
| [Orlando Tec Ciau] | Backend y datos | Pruebas / Documentación / integración | [ l23531101@cancun.tecnm.mx] |
| [Amanda Ideth Serrato Carmona] | Frontend y calidad | Backend / Diseño de interfaz / pruebas | [ l23531101@cancun.tecnm.mx] |
| [Eunice Esmeralda Uitzil Tuz] | Persistencia y seguridad | Backend / Coordinación / documentación | [l23531101@cancun.tecnm.mx ] |



**Regla:** Todos deben poder explicar todo el proyecto. Los roles secundarios evitan que dependamos de una sola persona.

## 2. Comunicación

- **Canal principal:** [Teams / WhatsApp ]
- **Tiempo de respuesta esperado:** [menos de 24 horas en días hábiles]
- **Reuniones:** [Lunes y Miércoles a las 18:00 hrs, duración 40 minutos]
- **Registro de acuerdos:** [Anotamos decisiones en `docs/decisiones.md` y en el canal del equipo`]

## 3. Trabajo en Git

- **Rama principal:** `main` (siempre ejecutable).
- **Ramas de trabajo:** `feat/[nombre]`, `fix/[nombre]`.
- **Commits:** mensajes claros, en imperativo y con alcance. Ejemplo: `feat: agrega endpoint de gastos`.
- **Revisión:** ningún cambio se integra a `main` sin que el otro integrante lo haya probado.
- **Tags:** `v0.1-hito1`, `v0.2-hito2`, `v0.3-hito3`, `v1.0-final`.
- **Prohibido:** subir `.env`, contraseñas, bases de datos locales o archivos de más de 10 MB.

## 4. Definición de “terminado”

Un cambio está terminado cuando:

- [✅] Funciona en local y las pruebas pasan.
- [✅ ] El contrato HTTP coincide con el README/OpenAPI.
- [✅ ] No hay secretos ni datos personales en el repositorio.
- [✅ ] El otro integrante lo revisó.
- [✅ ] El commit está en GitHub.

## 5. Reparto de trabajo por hito

| Hito | Responsable A | Responsable B | Apoyo mutuo |
| :--- | :--- | :--- | :--- |
| 1. Mock API | [Orlando] | [Amanda, Eunice] | [API simulada con datos de categorías y gastos] |
| 2. Auth y capas | [Eunice] | [Orlando, Amanda ] | [Sistema de login y estructura del backend ] |
| 3. Persistencia y OWASP | [Orlando] | [Eunice, Amanda ] | [Base de datos y medidas de seguridad] |
| 4. SPA y demo | [Amanda ] | [Orlando, Eunice ] | [Interfaz completa y presentación] |

Cada persona debe tener al menos **un commit significativo por hito**,✅ aunque el reparto no sea 50/50.

## 6. Conflictos

✅. Hablar directamente y documentar el acuerdo en el canal.
✅. Si no se resuelve en 48 horas, avisar al docente antes del checkpoint.
✅. El docente puede pedir una reunión, ajustar roles o aplicar un factor individual.
✅. El abandono de un integrante no debe impedir que el otro termine el proyecto.

## 7. Evaluación de pares

Se completa en el Hito 2 y en el Hito 4. Escala: 1 = Necesita mejorar | 5 = Excelente

| Criterio | [Orlando] | [Amanda] | [Eunice] |
| :--- | :---: | :---: |
| Cumplió sus tareas a tiempo | [ ] | [ ] | [ ] |
| Comunicación y disponibilidad | [ ] | [ ] | [ ] |
| Calidad del trabajo | [ ] | [ ] | [ ] |
| Comprensión del proyecto completo | [ ] | [ ] | [ ] |
| Apoyo al compañero | [ ] | [ ] | [ ] |

**Comentario confidencial:** [Se llena al final de cada hito]

La evaluación de pares es insumo para el factor individual; no se publica.

## 8. Compromisos

- [✅] Leímos la guía oficial y aceptamos el alcance.
- [✅ ] Conocemos las fechas de los hitos y checkpoints.
- [✅ ] Aceptamos la política de IA y autoría.
- [✅ ] Aceptamos el proceso de conflictos y la evaluación individual.

**Firmas:** [Orlando] · [Amanda]· [Eunice]
