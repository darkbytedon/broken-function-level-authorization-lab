import importlib.util
import sys
import unittest
from pathlib import Path

from app import app as remediated_app
from app import created_users as remediated_users


ROOT = Path(__file__).resolve().parent


def load_vulnerable_app():
    path = ROOT / "vulnerable-demo" / "app.py"

    spec = importlib.util.spec_from_file_location(
        "vulnerable_bfla_app", path
    )

    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)

    return module.app, module.created_users


vulnerable_app, vulnerable_users = load_vulnerable_app()


class BFLAAssessmentTests(unittest.TestCase):

    def setUp(self):
        self.vulnerable = vulnerable_app.test_client()
        self.remediated = remediated_app.test_client()

        vulnerable_users.clear()
        remediated_users.clear()

    def login(self, client, username, password):
        return client.post(
            "/api/login",
            json={
                "username": username,
                "password": password
            }
        )

    def test_vulnerable_endpoint_allows_unauthenticated_creation(self):
        response = self.vulnerable.post(
            "/api/admin/create-user",
            json={"username": "unauthorized"}
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(len(vulnerable_users), 1)

    def test_remediated_endpoint_requires_authentication(self):
        response = self.remediated.post(
            "/api/admin/create-user",
            json={"username": "unauthorized"}
        )

        self.assertEqual(response.status_code, 401)
        self.assertEqual(len(remediated_users), 0)

    def test_normal_user_is_forbidden(self):
        login = self.login(self.remediated, "alice", "alicepass")
        self.assertEqual(login.status_code, 200)

        response = self.remediated.post(
            "/api/admin/create-user",
            json={"username": "testuser"}
        )

        self.assertEqual(response.status_code, 403)
        self.assertEqual(len(remediated_users), 0)

    def test_support_user_is_forbidden(self):
        login = self.login(self.remediated, "bob", "bobpass")
        self.assertEqual(login.status_code, 200)

        response = self.remediated.post(
            "/api/admin/create-user",
            json={"username": "testuser"}
        )

        self.assertEqual(response.status_code, 403)
        self.assertEqual(len(remediated_users), 0)

    def test_admin_can_create_user(self):
        login = self.login(self.remediated, "admin", "adminpass")
        self.assertEqual(login.status_code, 200)

        response = self.remediated.post(
            "/api/admin/create-user",
            json={"username": "newuser"}
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(len(remediated_users), 1)
        self.assertEqual(
            remediated_users[0]["username"], "newuser"
        )

    def test_incorrect_password_is_rejected(self):
        response = self.login(
            self.remediated, "admin", "wrongpassword"
        )

        self.assertEqual(response.status_code, 401)

    def test_logout_prevents_further_admin_access(self):
        login = self.login(self.remediated, "admin", "adminpass")
        self.assertEqual(login.status_code, 200)

        logout = self.remediated.post("/api/logout")
        self.assertEqual(logout.status_code, 200)

        response = self.remediated.post(
            "/api/admin/create-user",
            json={"username": "afterlogout"}
        )

        self.assertEqual(response.status_code, 401)
        self.assertEqual(len(remediated_users), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
