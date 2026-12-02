from app.main import app

client = app.test_client()


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}

def test_get_tasks():
    response = client.get("/tasks")
    assert response.status_code == 200
    assert isinstance(response.get_json(),list)

def test_create_task():
    response=client.post("/tasks",json={"title": "Comprar leche"}  )
    assert response.status_code == 201
    assert response.get_json()["title"] == "Comprar leche"

def test_create_task_without_title():
    response = client.post("/tasks", json={})
    assert  response.status_code == 400
