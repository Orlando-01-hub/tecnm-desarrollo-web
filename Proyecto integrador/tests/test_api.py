import pytest
from fastapi.testclient import TestClient
import sys
sys.path.append("..")
from src.main import app

client = TestClient(app)

def test_crear_categoria_valido():
    """1. Crear principal válido → 201 con id"""
    resp = client.post(
        "/api/categorias",
        json={"nombre": "Alimentación", "descripcion": "Comida y bebidas", "color": "#FF5733"}
    )
    assert resp.status_code == 201
    data = resp.json()
    assert "id" in data
    assert data["nombre"] == "Alimentación"

def test_crear_categoria_invalido():
    """2. Crear principal con campo inválido → 422"""
    resp = client.post("/api/categorias", json={})
    assert resp.status_code == 422

def test_listar_categorias():
    """3. Listar principales → 200 con lista"""
    client.post("/api/categorias", json={"nombre": "Transporte", "color": "#33FF55"})
    resp = client.get("/api/categorias")
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)
    assert len(resp.json()) >= 1

def test_crear_gasto_valido():
    """4. Crear hijo válido → 201"""
    cat = client.post("/api/categorias", json={"nombre": "Personal", "color": "#3388FF"})
    cat_id = cat.json()["id"]
    resp = client.post(
        f"/api/categorias/{cat_id}/gastos",
        json={"monto": 150.50, "descripcion": "Compra en tienda"}
    )
    assert resp.status_code == 201
    assert resp.json()["monto"] == 150.50

def test_crear_gasto_categoria_inexistente():
    """5. Crear hijo en padre inexistente → 404"""
    resp = client.post(
        "/api/categorias/9999/gastos",
        json={"monto": 50, "descripcion": "Prueba"}
    )
    assert resp.status_code == 404

def test_listar_gastos_de_categoria():
    """6. Listar hijos del padre → 200 con lista"""
    cat = client.post("/api/categorias", json={"nombre": "Hogar", "color": "#FF33AA"})
    cat_id = cat.json()["id"]
    client.post(f"/api/categorias/{cat_id}/gastos", json={"monto": 200, "descripcion": "Luz"})
    client.post(f"/api/categorias/{cat_id}/gastos", json={"monto": 150, "descripcion": "Agua"})
    resp = client.get(f"/api/categorias/{cat_id}/gastos")
    assert resp.status_code == 200
    gastos = resp.json()
    assert len(gastos) == 2

def test_eliminar_y_consultar_gasto():
    """7. Eliminar hijo y consultarlo → 204 y luego 404"""
    cat = client.post("/api/categorias", json={"nombre": "Test", "color": "#000000"})
    cat_id = cat.json()["id"]
    gasto = client.post(f"/api/categorias/{cat_id}/gastos", json={"monto": 100, "descripcion": "Eliminar"})
    gasto_id = gasto.json()["id"]
    del_resp = client.delete(f"/api/gastos/{gasto_id}")
    assert del_resp.status_code == 204
    get_resp = client.get(f"/api/gastos/{gasto_id}")
    assert get_resp.status_code == 404

def test_metodo_no_permitido():
    """8. Verbo no permitido → 405"""
    resp = client.patch("/api/gastos/1", json={"monto": 999})
    assert resp.status_code == 405
