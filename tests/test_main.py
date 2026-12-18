
def test_root_endpoint(client):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to TaskFlow API"


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_task(client):
    response = client.post(
        "/tasks",
        json={
            "title": "Learn Docker",
            "description": "Build a container",
        },
    )
    assert response.status_code == 201
    assert response.json()["title"] == "Learn Docker"
    assert response.json()["completed"] is False


def test_list_tasks(client):
    client.post("/tasks", json={"title": "Test task"})
    response = client.get("/tasks")

    assert response.status_code == 200
    assert any(
        task["title"] == "Test task"
        for task in response.json()
    )


def test_get_missing_task(client):
    response = client.get("/tasks/999999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"


def test_update_task(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Original title"},
    )
    task_id = create_response.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"completed": True},
    )

    assert response.status_code == 200
    assert response.json()["completed"] is True


def test_delete_task(client):
    create_response = client.post(
        "/tasks",
        json={"title": "Task to delete"},
    )
    task_id = create_response.json()["id"]

    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 204

    get_response = client.get(f"/tasks/{task_id}")
    assert get_response.status_code == 404


def test_reject_empty_title(client):
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 422
