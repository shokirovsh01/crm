import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.modules.users.models import Role, User, UserRole
from app.shared.database import get_db, enable_foreign_keys
from app.shared.security import hash_password
from sqlalchemy import event


class CRMTest(unittest.TestCase):
    def setUp(self):
        engine = create_engine("sqlite://", poolclass=StaticPool,
                               connect_args={"check_same_thread": False})
        event.listen(engine, "connect", enable_foreign_keys)
        self.addCleanup(engine.dispose)
        session = sessionmaker(engine)

        def test_db():
            with session() as db:
                yield db

        self.enterContext(patch.dict(app.dependency_overrides, {get_db: test_db}))
        self.enterContext(patch("app.main.engine", engine))
        self.client = self.enterContext(TestClient(app))
        with session() as db:
            user = User(phone_number="10001", password=hash_password("example123"))
            db.add(UserRole(user_obj=user, role_obj=Role(name="admin")))
            db.commit()

    def login(self, phone="10001"):
        res = self.client.post("/auth/login", json={"phone_number": phone, "password": "example123"})
        self.client.headers["Authorization"] = "Bearer " + res.json()["access_token"]

    def post(self, path, **data):
        res = self.client.post(path, json=data)
        self.assertEqual(res.status_code, 200, res.text)
        return res.json()["id"]

    def test_access(self):
        for path in ["/users", "/courses", "/grades"]:
            self.assertIn(self.client.get(path).status_code, (401, 403))
        self.assertIn(self.client.post("/auth/register", json={}).status_code, (401, 403))
        self.login()
        self.assertEqual(self.client.delete("/users/1").status_code, 409)
        self.post("/auth/register", phone_number="10002", password="example123")
        self.login("10002")
        self.assertEqual(self.client.get("/users").status_code, 403)
        self.assertEqual(self.client.delete("/courses/1").status_code, 403)

    def test_schedule(self):
        self.login()
        course = self.post("/courses", name="Python", price=350)
        group = self.post("/groups", course_id=course, title="A")
        week = self.post("/weeks", group_id=group, name="1")
        day = self.post("/days", week_id=week, data="2026-12-18")
        lesson = dict(group=group, day=day, start_time="09:00", end_time="10:00")
        item = self.post("/timetable", **lesson)
        self.assertEqual(self.client.patch(f"/timetable/{item}", json={"end_time":"08:00"}).status_code, 422)
        self.assertEqual(self.client.post("/timetable", json=dict(lesson, group=999)).status_code, 422)
        self.post("/attendance", student=1, day=day)
        self.post("/grades", student=1, day_id=day, score=95)
        self.assertEqual(self.client.post("/grades", json=dict(student=1, day_id=day, score=101)).status_code, 422)
        self.assertEqual(self.client.delete(f"/courses/{course}").status_code, 200)
        self.assertEqual(self.client.get("/timetable").json(), [])
