from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from typing import List, Dict
import sys
sys.path.append("..")
from src.models import Categoria, CategoriaCreate, Gasto, GastoCreate

app = FastAPI(
    title="MiGasto API — Control de Gastos",
    version="0.1.0",
    description="Hito 1: Mock API con Categorías y Gastos"
)

# Usuario fijo para Hito 1
USUARIO_FIJO = 1

# ========== ALMACENAMIENTO EN MEMORIA ==========
categorias: List[Categoria] = []
gastos: List[Gasto] = []
contador_categorias = 1
contador_gastos = 1

# ========== SOBRE DE ERRORES UNIFORME ==========
def error_response(status_code: int, codigo: str, mensaje: str):
    return JSONResponse(
        status_code=status_code,
        content={"error": {"codigo": codigo, "mensaje": mensaje}}
    )

# ========== RUTAS ==========

@app.get("/health")
def health_check():
    return {"status": "ok"}

# --- Categorías ---
@app.get("/api/categorias", response_model=List[Categoria])
def listar_categorias():
    return categorias

@app.post("/api/categorias", response_model=Categoria, status_code=201)
def crear_categoria(data: CategoriaCreate):
    global contador_categorias
    nueva = Categoria(
        id=contador_categorias,
        nombre=data.nombre,
        descripcion=data.descripcion,
        color=data.color,
        usuario_id=USUARIO_FIJO
    )
    categorias.append(nueva)
    contador_categorias += 1
    return nueva

@app.get("/api/categorias/{categoria_id}/gastos", response_model=List[Gasto])
def listar_gastos_de_categoria(categoria_id: int):
    # Verificar que la categoría exista
    cat = next((c for c in categorias if c.id == categoria_id), None)
    if not cat:
        raise HTTPException(status_code=404, detail="Categoría no encontrada")
    return [g for g in gastos if g.categoria_id == categoria_id]

@app.post("/api/categorias/{categoria_id}/gastos", response_model=Gasto, status_code=201)
def crear_gasto(categoria_id: int, data: GastoCreate):
    global contador_gastos
    cat = next((c for c in categorias if c.id == categoria_id), None)
    if not cat:
        return error_response(404, "NO_EXISTE", f"Categoría {categoria_id} no encontrada")
    nuevo = Gasto(
        id=contador_gastos,
        categoria_id=categoria_id,
        monto=data.monto,
        descripcion=data.descripcion,
        fecha=data.fecha
    )
    gastos.append(nuevo)
    contador_gastos += 1
    return nuevo

@app.get("/api/gastos/{gasto_id}", response_model=Gasto)
def consultar_gasto(gasto_id: int):
    g = next((x for x in gastos if x.id == gasto_id), None)
    if not g:
        raise HTTPException(status_code=404, detail="Gasto no encontrado")
    return g

@app.delete("/api/gastos/{gasto_id}", status_code=204)
def eliminar_gasto(gasto_id: int):
    global gastos
    g = next((x for x in gastos if x.id == gasto_id), None)
    if not g:
        raise HTTPException(status_code=404, detail="Gasto no encontrado")
    gastos = [x for x in gastos if x.id != gasto_id]
    return None

# Manejar método no permitido
@app.api_route("/api/gastos/{gasto_id}", methods=["PATCH", "PUT"])
def metodo_no_permitido(gasto_id: int):
    return error_response(405, "METODO_NO_PERMITIDO", "Método no permitido")
