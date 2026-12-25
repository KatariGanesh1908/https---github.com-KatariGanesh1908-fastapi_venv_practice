import pytest

from fastapi.testclient import TestClient
from app import app


@pytest.fixture
def home_response(client):
    return client.get("/")

@pytest.fixture(scope="function")
def client():
    print("\n[SETUP] Creating a new TestClient")

    test_client = TestClient(app)

    yield test_client

    print("\n[TEARDOWN] TestClient test completed")

@pytest.mark.smoke
def test_home(home_response):
    assert home_response.status_code == 200



import pytest

@pytest.mark.regression
@pytest.mark.parametrize("a, b, expected", [
    (10, 20, 30),
    (5, 5, 10),
    (-5, 5, 0),
    (0, 0, 0),
    (100, 200, 300)
])
def test_addition(client, a, b, expected):
    response = client.get(f"/add?a={a}&b={b}")

    assert response.status_code == 200
    assert response.json()["result"] == expected


def test_addition_invalid_input(client):
    response = client.get("/add?a=hello&b=20")

    assert response.status_code == 422
    
def test_addition_missing_parameter(client):
    response = client.get("/add?a=10")

    assert response.status_code == 422
@pytest.mark.parametrize("a, b, expected", [
    (10, 5, 5),
    (20, 10, 10),
    (5, 10, -5),
    (0, 0, 0),
    (-5, 5, -10),
])
def test_subtraction(client,a, b, expected):
    response = client.get(f"/subtract?a={a}&b={b}")

    assert response.status_code == 200
    assert response.json()["result"] == expected
    assert response.json()["operation"] == "subtraction"
    
@pytest.mark.parametrize("a, b, expected", [
    (10, 5, 50),
    (5, 5, 25),
    (-5, 5, -25),
    (0, 10, 0),
    (-5, -5, 25),
])
def test_multiplication(client,a, b, expected):
    response = client.get(f"/multiply?a={a}&b={b}")

    assert response.status_code == 200
    assert response.json()["result"] == expected
    assert response.json()["operation"] == "multiplication"
    
@pytest.mark.parametrize("a, b, expected", [
    (10, 2, 5),
    (7, 2, 3.5),
    (20, 5, 4),
    (-10, 2, -5),
])
def test_division(client,a, b, expected):
    response = client.get(f"/divide?a={a}&b={b}")

    assert response.status_code == 200
    assert response.json()["result"] == expected
    assert response.json()["operation"] == "division"
    
    
    
def test_division_by_zero(client):
    response = client.get("/divide?a=10&b=0")

    assert response.status_code == 400
    assert response.json()["detail"] == "Cannot divide by zero"
    
def test_addition_response_structure(client):
    response = client.get("/add?a=10&b=20")

    assert response.status_code == 200

    assert response.json() == {
        "environment": "venv1",
        "operation": "addition",
        "result": 30
    }
    
def test_addition_response_data_types(client):
    response = client.get("/add?a=10&b=20")

    data = response.json()

    assert isinstance(data["environment"], str)
    assert isinstance(data["operation"], str)
    assert isinstance(data["result"], int)
    

def test_invalid_endpoint(client):
    response = client.get("/invalid-endpoint")

    assert response.status_code == 404
    
def test_addition_wrong_http_method(client):
    response = client.post("/add?a=10&b=20")

    assert response.status_code == 405
    
