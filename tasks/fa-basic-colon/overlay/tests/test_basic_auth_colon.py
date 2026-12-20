from base64 import b64encode
from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi.testclient import TestClient

app = FastAPI()
security = HTTPBasic()


@app.get("/users/me")
def read_current_user(credentials: Annotated[HTTPBasicCredentials, Depends(security)]):
    return {"username": credentials.username, "password": credentials.password}


client = TestClient(app)


def basic(value: str) -> dict[str, str]:
    return {"Authorization": "Basic " + b64encode(value.encode()).decode()}


def test_simple_credentials():
    response = client.get("/users/me", headers=basic("alice:secret"))
    assert response.status_code == 200
    assert response.json() == {"username": "alice", "password": "secret"}


def test_password_with_colon():
    response = client.get("/users/me", headers=basic("alice:p:ss:word"))
    assert response.status_code == 200
    assert response.json() == {"username": "alice", "password": "p:ss:word"}


def test_empty_password_after_colon():
    response = client.get("/users/me", headers=basic("bob::"))
    assert response.status_code == 200
    assert response.json() == {"username": "bob", "password": ":"}
