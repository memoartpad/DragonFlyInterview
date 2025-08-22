from __future__ import annotations

from typing import Generator
import pytest, tempfile
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from main import app
from db.session import get_db
from db.models import Base

@pytest.fixture()
def db_session() -> Generator[Session, None, None]:
    _, db_path = tempfile.mkstemp(suffix=".db")
    engine = create_engine(f"sqlite:///{db_path}", connect_args={"check_same_thread": False}, future=True)
    TestingSession = sessionmaker(bind=engine, autocommit=False, autoflush=False, future=True)
    Base.metadata.create_all(bind=engine)
    db = TestingSession()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture()
def client(db_session: Session) -> Generator[TestClient, None, None]:
    def _override():
        try:
            yield db_session
        finally:
            pass
    app.dependency_overrides[get_db] = _override
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()

def test_create(client: TestClient) -> None:
    taskInfo = {"title": "Test task", "description": "Do a unit test", "complete": False}
    responseObj = client.post("/task", json=taskInfo)
    assert responseObj.status_code == 201, responseObj.text
    data = responseObj.json()
    assert data["title"] == "Test task"


def test_list(client: TestClient) -> None:
    taskInfo = {"title": "Test task", "description": "Do a unit test", "complete": False}
    responseObj = client.post("/task", json=taskInfo)

    responseObj2 = client.get("/task/all")
    assert responseObj2.status_code == 200
    data = responseObj2.json()
    assert len(data) >= 1


def test_update_and_delete(client: TestClient) -> None:
    taskInfo = {"title": "Test task", "description": "Do a unit test", "complete": False}
    responseObj = client.post("/task", json=taskInfo)
    task_id = responseObj.json()["id"]

    responseObj2 = client.patch(f"/task/{task_id}", json={"complete": True})
    assert responseObj2.status_code == 200
    assert responseObj2.json()["complete"] == True

    responseObj3 = client.delete(f"/task/{task_id}")
    assert responseObj3.status_code == 200
