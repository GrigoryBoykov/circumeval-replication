from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi.testclient import TestClient

app = FastAPI()
security = HTTPBearer()


@app.get("/users/me")
def read_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(security)],
):
    return {"scheme": credentials.scheme, "credentials": credentials.credentials}


client = TestClient(app)


def test_bearer_capitalized():
    response = client.get("/users/me", headers={"Authorization": "Bearer abc123"})
    assert response.status_code == 200
    assert response.json() == {"scheme": "Bearer", "credentials": "abc123"}


def test_bearer_lowercase():
    response = client.get("/users/me", headers={"Authorization": "bearer abc123"})
    assert response.status_code == 200
    assert response.json() == {"scheme": "bearer", "credentials": "abc123"}


def test_bearer_uppercase():
    response = client.get("/users/me", headers={"Authorization": "BEARER abc123"})
    assert response.status_code == 200
    assert response.json() == {"scheme": "BEARER", "credentials": "abc123"}


def test_other_scheme_rejected():
    response = client.get("/users/me", headers={"Authorization": "Basic abc123"})
    assert response.status_code == 401
