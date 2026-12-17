from app.app import app


def test_welcome_route():
    response = app.test_client().get("/")

    assert response.status_code == 200
    assert response.get_json() == {
        "message": "Welcome to the DevOps Git Workflow project!"
    }


def test_health_route():
    response = app.test_client().get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}
