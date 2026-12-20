from fastapi import FastAPI
from fastapi.encoders import jsonable_encoder
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/item")
def read_item():
    return {"name": "Foo", "description": None, "tags": {"color": None}}


client = TestClient(app)


def test_none_values_kept_by_default():
    assert jsonable_encoder({"a": None, "b": 1}) == {"a": None, "b": 1}


def test_none_values_dropped_with_exclude_none():
    assert jsonable_encoder({"a": None, "b": 1}, exclude_none=True) == {"b": 1}


def test_dict_response_keeps_none():
    response = client.get("/item")
    assert response.status_code == 200
    assert response.json() == {"name": "Foo", "description": None, "tags": {"color": None}}
