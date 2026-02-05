def test_create_product(client):
    response = client.post(
        "/api/v1/products/",
        json={"name": "Test Product", "price": 10.5},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Test Product"
    assert "id" in data

def test_read_products(client):
    client.post(
        "/api/v1/products/",
        json={"name": "Test Product 1", "price": 10.5},
    )
    client.post(
        "/api/v1/products/",
        json={"name": "Test Product 2", "price": 20.0},
    )
    response = client.get("/api/v1/products/")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2

def test_read_product(client):
    response = client.post(
        "/api/v1/products/",
        json={"name": "Test Product", "price": 10.5},
    )
    product_id = response.json()["id"]
    
    response = client.get(f"/api/v1/products/{product_id}")
    assert response.status_code == 200
    assert response.json()["name"] == "Test Product"

def test_update_product(client):
    response = client.post(
        "/api/v1/products/",
        json={"name": "Old Name", "price": 10.0},
    )
    product_id = response.json()["id"]

    response = client.put(
        f"/api/v1/products/{product_id}",
        json={"name": "New Name", "price": 15.0},
    )
    assert response.status_code == 200
    assert response.json()["name"] == "New Name"
    assert response.json()["price"] == 15.0

def test_delete_product(client):
    response = client.post(
        "/api/v1/products/",
        json={"name": "To Delete", "price": 10.0},
    )
    product_id = response.json()["id"]

    response = client.delete(f"/api/v1/products/{product_id}")
    assert response.status_code == 204

    response = client.get(f"/api/v1/products/{product_id}")
    assert response.status_code == 404
