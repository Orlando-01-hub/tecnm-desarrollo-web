import pytest
from httpx import AsyncClient
import sys
sys.path.append("..")
from src.main import app

@pytest.mark.asyncio
class TestHito1:

    # 1. Crear principal válido → 201 con id
    async def test_crear_categoria_valido(self):
        async with AsyncClient(app=app, base_url="http://test") as client:
            resp = await client.post(
                "/api/categorias",
                json={"nombre": "Alimentación", "descripcion": "Comida y bebidas", "color": "#FF5733"}
            )
        assert resp.status_code == 201
        data = resp.json()
        assert "id" in data
        assert data["nombre"] == "Alimentación"

    # 2. Crear principal con campo inválido → 422
    async def test_crear_categoria_invalido(self):
        async with AsyncClient(app=app, base_url="http://test") as client:
            resp = await client.post("/api/categorias", json={})
        assert resp.status_code == 422

    # 3. Listar principales → 200 con lista
    async def test_listar_categorias(self):
        async with AsyncClient(app=app, base_url="http://test") as client:
            await client.post("/api/categorias", json={"nombre": "Transporte", "color": "#33FF55"})
            resp = await client.get("/api/categorias")
        assert resp.status_code == 200
        assert isinstance(resp.json(), list)
        assert len(resp.json()) >= 1

    # 4. Crear hijo válido → 201
    async def test_crear_gasto_valido(self):
        async with AsyncClient(app=app, base_url="http://test") as client:
            cat = await client.post("/api/categorias", json={"nombre": "Personal", "color": "#3388FF"})
            cat_id = cat.json()["id"]
            resp = await client.post(
                f"/api/categorias/{cat_id}/gastos",
                json={"monto": 150.50, "descripcion": "Compra en tienda"}
            )
        assert resp.status_code == 201
        assert resp.json()["monto"] == 150.50

    # 5. Crear hijo en padre inexistente → 404
    async def test_crear_gasto_categoria_inexistente(self):
        async with AsyncClient(app=app, base_url="http://test") as client:
            resp = await client.post(
                "/api/categorias/9999/gastos",
                json={"monto": 50, "descripcion": "Prueba"}
            )
        assert resp.status_code == 404

    # 6. Listar hijos del padre → 200 con lista
    async def test_listar_gastos_de_categoria(self):
        async with AsyncClient(app=app, base_url="http://test") as client:
            cat = await client.post("/api/categorias", json={"nombre": "Hogar", "color": "#FF33AA"})
            cat_id = cat.json()["id"]
            await client.post(f"/api/categorias/{cat_id}/gastos", json={"monto": 200, "descripcion": "Luz"})
            await client.post(f"/api/categorias/{cat_id}/gastos", json={"monto": 150, "descripcion": "Agua"})
            resp = await client.get(f"/api/categorias/{cat_id}/gastos")
        assert resp.status_code == 200
        gastos = resp.json()
        assert len(gastos) == 2

    # 7. Eliminar hijo y consultarlo → 204 y luego 404
    async def test_eliminar_y_consultar_gasto(self):
        async with AsyncClient(app=app, base_url="http://test") as client:
            cat = await client.post("/api/categorias", json={"nombre": "Test", "color": "#000000"})
            cat_id = cat.json()["id"]
            gasto = await client.post(f"/api/categorias/{cat_id}/gastos", json={"monto": 100, "descripcion": "Eliminar"})
            gasto_id = gasto.json()["id"]
            # Eliminar
            del_resp = await client.delete(f"/api/gastos/{gasto_id}")
            assert del_resp.status_code == 204
            # Consultar después de eliminar
            get_resp = await client.get(f"/api/gastos/{gasto_id}")
            assert get_resp.status_code == 404

    # 8. Verbo no permitido → 405
    async def test_metodo_no_permitido(self):
        async with AsyncClient(app=app, base_url="http://test") as client:
            resp = await client.patch("/api/gastos/1", json={"monto": 999})
        assert resp.status_code == 405
