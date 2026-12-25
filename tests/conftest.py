import pytest
from fastapi.testclient import TestClient
from app import app


@pytest.fixture(scope="function")
def client():
    print("\n[SETUP] Creating a new TestClient")

    test_client = TestClient(app)

    yield test_client

    print("\n[TEARDOWN] TestClient test completed")