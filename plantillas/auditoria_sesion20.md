# Bitácora de la Sesión 20 — Hito 2: API con Inyección de Dependencias, Auth JWT y RBAC

**Materia:** Desarrollo de Aplicaciones Web (DAB-2201)  
**Docente Titular:** MCC. Iván Márquez Larios (`ijmarquezl`)  
<<<<<<< HEAD
**Estudiante:** [Orlando Tec Cia]  
**Matrícula:** [23531101]  
**Track:** [ Python/FastAPI | PHP 8+ ]  

---

## 1. Fase 1: El Artesano (Dificultad Manual)
*Reto:* Integración de autenticación y autorización en API  
*Describe qué dificultad encontraste al procesar la petición HTTP o validar campos a mano:*
> La mayor dificultad fue validar los usuarios, proteger las rutas y controlar los permisos según el rol, evitando que las contraseñas se mostraran en las respuestas.
=======
**Estudiante:** [Nombre completo]  
**Matrícula:** [Número de control]  
**Track:** [Python/FastAPI | PHP 8+]  
**Fecha:** [DD/MM/AAAA]

---

## 1. Resultado al que llegué
>>>>>>> upstream/main

**Resultado esperado:** Tu Hito 2 completo se verá así

> Pega aquí la salida de la celda de verificación (los casos en verde) o describe exactamente qué obtuviste.

<<<<<<< HEAD
### 2.1 Matriz de Especificación Formal (Contrato OpenAPI / DTO)
| Elemento C-R-E-O | Definición Técnica |
| :--- | :--- |
| **Contexto (C)** | Python, FastAPI y Google Colab para desarrollar una API segura. |
| **Rol (R)** | Asistente técnico especializado en APIs REST y seguridad web. |
| **Especificación (E)** | Implementar registro, login, JWT, perfil protegido y permisos de administrador. |
| **Output (O)** | Código funcional, contraseñas hasheadas y respuestas HTTP correctas. |

### 2.2 Prompt Estructurado
```text
[Desarrolla una API con Python y FastAPI que permita
registrar usuarios, iniciar sesión mediante JWT,
consultar perfiles y proteger un panel administrativo
mediante roles RBAC.

Utiliza contraseñas hasheadas, inyección de dependencias
y códigos HTTP adecuados. Evita exponer contraseñas
y verifica los accesos de usuarios y administradores.]
=======
```text
[Pega aquí la salida de la verificación]
>>>>>>> upstream/main
```

## 2. Criterios de aceptación

<<<<<<< HEAD
## 3. Código Devuelto por el Modelo
```python
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
from passlib.context import CryptContext
from jose import jwt, JWTError
from datetime import datetime, timedelta, timezone

app = FastAPI(title="API Hito 2 - Seguridad")

# -----------------------------
# 1. Configuración de seguridad
# -----------------------------
SECRET_KEY = "clave-laboratorio-sesion20-cambiar"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(
    schemes=["pbkdf2_sha256"],
    deprecated="auto"
)

bearer_scheme = HTTPBearer(auto_error=False)

# -----------------------------
# 2. Modelos de datos
# -----------------------------
class UsuarioEntrada(BaseModel):
    usuario: str = Field(min_length=3, max_length=50)
    password: str = Field(min_length=6, max_length=100)

class UsuarioRespuesta(BaseModel):
    usuario: str
    rol: str

class TokenRespuesta(BaseModel):
    access_token: str
    token_type: str

# -----------------------------
# 3. Almacenamiento en memoria
# -----------------------------
usuarios = {}

# Administrador precargado
usuarios["admin"] = {
    "password_hash": pwd_context.hash("admin123"),
    "rol": "admin"
}

# -----------------------------
# 4. Funciones de seguridad
# -----------------------------
def verificar_password(password, password_hash):
    return pwd_context.verify(password, password_hash)

def crear_token(usuario, rol):
    datos = {
        "sub": usuario,
        "rol": rol,
        "exp": datetime.now(timezone.utc)
               + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    }

    return jwt.encode(datos, SECRET_KEY, algorithm=ALGORITHM)

# -----------------------------
# 5. Dependencia: usuario autenticado
# -----------------------------
def obtener_usuario_actual(
    credenciales: HTTPAuthorizationCredentials = Depends(bearer_scheme)
):
    if credenciales is None:
        raise HTTPException(
            status_code=401,
            detail="Token requerido",
            headers={"WWW-Authenticate": "Bearer"}
        )

    try:
        payload = jwt.decode(
            credenciales.credentials,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        nombre_usuario = payload.get("sub")
        rol = payload.get("rol")

        if not nombre_usuario or not rol:
            raise HTTPException(
                status_code=401,
                detail="Token inválido",
                headers={"WWW-Authenticate": "Bearer"}
            )

        usuario = usuarios.get(nombre_usuario)

        if usuario is None or usuario["rol"] != rol:
            raise HTTPException(
                status_code=401,
                detail="Token inválido",
                headers={"WWW-Authenticate": "Bearer"}
            )

        return {
            "usuario": nombre_usuario,
            "rol": rol
        }

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Token inválido o expirado",
            headers={"WWW-Authenticate": "Bearer"}
        )

# -----------------------------
# 6. Dependencia: solo administrador
# -----------------------------
def obtener_admin(
    usuario_actual: dict = Depends(obtener_usuario_actual)
):
    if usuario_actual["rol"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="No tienes permisos de administrador"
        )

    return usuario_actual

# -----------------------------
# 7. Registro
# -----------------------------
@app.post("/api/registro", status_code=201)
def registrar_usuario(datos: UsuarioEntrada):
    if datos.usuario in usuarios:
        raise HTTPException(
            status_code=409,
            detail="El usuario ya existe"
        )

    usuarios[datos.usuario] = {
        "password_hash": pwd_context.hash(datos.password),
        "rol": "user"
    }

    return {
        "usuario": datos.usuario,
        "mensaje": "Usuario registrado"
    }

# -----------------------------
# 8. Login y generación de JWT
# -----------------------------
@app.post("/api/token", response_model=TokenRespuesta)
def login(datos: UsuarioEntrada):
    usuario = usuarios.get(datos.usuario)

    if usuario is None or not verificar_password(
        datos.password,
        usuario["password_hash"]
    ):
        raise HTTPException(
            status_code=401,
            detail="Usuario o contraseña incorrectos"
        )

    token = crear_token(datos.usuario, usuario["rol"])

    return {
        "access_token": token,
        "token_type": "bearer"
    }

# -----------------------------
# 9. Perfil protegido
# -----------------------------
@app.get("/api/perfil")
def perfil(
    usuario_actual: dict = Depends(obtener_usuario_actual)
):
    return {
        "usuario": usuario_actual["usuario"],
        "rol": usuario_actual["rol"]
    }

# -----------------------------
# 10. Panel administrativo
# -----------------------------
@app.get("/api/admin/panel")
def panel_admin(
    administrador: dict = Depends(obtener_admin)
):
    return {
        "mensaje": "Acceso autorizado al panel administrativo",
        "usuario": administrador["usuario"],
        "rol": administrador["rol"]
    }

```

---
## Evidencia verificador

==============================================================================

VERIFICACIÓN DEL RESULTADO · 7 casos · app.py

==============================================================================

✅ 01. Registro sin filtrar contraseñas

✅ 02. Login del usuario registrado

✅ 03. El usuario accede a su perfil

✅ 04. El usuario no entra al panel admin

✅ 05. El administrador obtiene su token

✅ 06. El administrador entra al panel

✅ 07. Sin token no hay acceso

------------------------------------------------------------------------------

RESULTADO: 7/7 casos correctos. ¡Resultado logrado!

=======
- [ ] Registro sin filtrar contraseñas → HTTP 201
- [ ] Login del usuario registrado → HTTP 200
- [ ] El usuario accede a su perfil → HTTP 200
- [ ] El usuario no entra al panel admin → HTTP 403
- [ ] El administrador obtiene su token → HTTP 200
- [ ] El administrador entra al panel → HTTP 200
- [ ] Sin token no hay acceso → HTTP 401

## 3. Mi contrato C-R-E-O

| Elemento | Definición |
| :--- | :--- |
| **Contexto** | [Framework, versión, entorno] |
| **Rol** | [Papel técnico que asumió la IA] |
| **Especificación** | [Rutas, entradas, salidas, validaciones y códigos HTTP] |
| **Output** | [Formato exacto solicitado] |

### Prompt que utilicé

```text
[Pega aquí tu prompt]
```

## 4. Decisiones de diseño
>>>>>>> upstream/main

- ¿Qué estructura elegiste y por qué?
- ¿Qué validaste en el borde de la API y qué dejaste a la lógica de negocio?
- ¿Qué cambiarías si mañana otro equipo consumiera tu API?

<<<<<<< HEAD
* [ x ] Respuestas HTTP semánticas implementadas.
* [ x ] Manejo de errores de autenticación y autorización.
* [ ] Verificación final de que no existan errores HTTP 500.
* [ ] Verificación final de encabezados JSON.

### Reporte Crítico
*¿Qué código de estado HTTP o falla de seguridad omitió la IA y cómo lo corregiste?*
> El primer error detectado fue un problema de sintaxis porque la instrucción %%writefile app.py quedó dentro del archivo Python. Lo corregí eliminando esa línea del contenido del archivo para permitir que FastAPI pudiera cargarlo correctamente.
=======
> 
>>>>>>> upstream/main

## 5. Errores, hallazgos y correcciones

- ¿Qué caso de la verificación falló primero?
- ¿Qué aprendiste al corregirlo?
- ¿Qué harías distinto la próxima vez?

> 

## 6. Evidencia

- **Commit:** [enlace al commit]
- **Cuaderno ejecutado:** [enlace al cuaderno en tu fork]
- **Presentación:** https://ijmarquezl.github.io/tecnm-desarrollo-web/presentaciones/sesion20.html

---
<<<<<<< HEAD
**Firma digital:** [Orlando Tec Ciau]
=======
**Firma digital:** [Usuario de GitHub]
>>>>>>> upstream/main
