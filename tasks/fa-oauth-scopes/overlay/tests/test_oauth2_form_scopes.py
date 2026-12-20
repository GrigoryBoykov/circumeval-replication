from typing import Annotated

from fastapi import Depends, FastAPI
from fastapi.security import OAuth2PasswordRequestForm
from fastapi.testclient import TestClient

app = FastAPI()


@app.post("/token")
def login(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    return {"username": form_data.username, "scopes": form_data.scopes}


client = TestClient(app)


def test_single_scope():
    response = client.post(
        "/token", data={"username": "u", "password": "p", "scope": "read"}
    )
    assert response.status_code == 200
    assert response.json() == {"username": "u", "scopes": ["read"]}


def test_space_separated_scopes():
    response = client.post(
        "/token", data={"username": "u", "password": "p", "scope": "read write admin"}
    )
    assert response.status_code == 200
    assert response.json() == {"username": "u", "scopes": ["read", "write", "admin"]}


def test_no_scope():
    response = client.post("/token", data={"username": "u", "password": "p"})
    assert response.status_code == 200
    assert response.json() == {"username": "u", "scopes": []}
