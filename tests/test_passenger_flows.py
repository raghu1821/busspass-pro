"""Regression checks using Flask's client, no network or real accounts."""
import importlib.util
import io
import os
from pathlib import Path
import re
import secrets
import sys
import unittest
from unittest.mock import MagicMock, patch

from werkzeug.security import check_password_hash, generate_password_hash

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


class PassengerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        config = {name: secrets.token_hex(16) for name in (
            "DB_HOST", "DB_USER", "DB_PASSWORD", "DB_NAME", "SECRET_KEY"
        )}
        spec = importlib.util.spec_from_file_location("app", ROOT / "app.py")
        cls.module = importlib.util.module_from_spec(spec)
        with patch.dict(os.environ, config, clear=True), patch("dotenv.load_dotenv"), \
                patch("mysql.connector.connect"):
            spec.loader.exec_module(cls.module)
        cls.module.app.config.update(TESTING=True)

    def setUp(self):
        self.db = MagicMock()
        self.cursor = self.db.cursor.return_value
        self.cursor.__enter__.return_value = self.cursor
        self.cursor.fetchone.return_value = None
        mocked_db = patch.object(self.module, "get_db", return_value=self.db)
        mocked_db.start()
        self.addCleanup(mocked_db.stop)
        self.client = self.module.app.test_client()
        with self.client.session_transaction() as session:
            session.update(user="Example Passenger", passenger_id=27)

    def test_application_stores_account_id(self):
        result = self.client.post("/apply_pass", data={
            "route_id": "1", "pass_type": "Monthly", "duration": "1"
        })
        self.assertTrue(result.location.startswith("/dashboard"))
        query, args = self.cursor.execute.call_args.args
        self.assertIn("INSERT INTO pass_application", query)
        self.assertIn("(passenger_id,", query)
        self.assertEqual(args[0], 27)
        self.assertEqual(args[-1], "Pending")

    def test_renewal_uses_same_account(self):
        self.cursor.fetchone.side_effect = [{"pass_type": "Monthly"}, None, {"route_id": 2}]
        result = self.client.get("/renew_pass/8")
        self.assertTrue(result.location.startswith("/dashboard"))
        query, args = self.cursor.execute.call_args.args
        self.assertIn("INSERT INTO pass_application (passenger_id,", query)
        self.assertEqual(args[0], 27)
        self.assertEqual(self.cursor.execute.call_args_list[0].args[1], (8, 27))

    def test_verification_only_updates_the_selected_account(self):
        with self.client.session_transaction() as session:
            session["admin"] = "reviewer"
        result = self.client.get("/admin/verify_doc/27")
        self.assertTrue(result.location.startswith("/admin"))
        query, args = self.cursor.execute.call_args.args
        self.assertIn("WHERE passenger_id=%s", query)
        self.assertEqual(args, (27,))

    def test_registration_stores_a_hash(self):
        password = secrets.token_urlsafe(18)
        result = self.client.post("/register", data={
            "full_name": "Example Passenger", "email": "passenger@example.invalid",
            "phone": "9000000000", "address": "Example campus", "category": "Student",
            "password": password, "photo": (io.BytesIO(b"fixture"), "photo.png")
        })
        self.assertTrue(result.location.startswith("/login"))
        query, args = self.cursor.execute.call_args.args
        self.assertIn("INSERT INTO passenger", query)
        self.assertNotIn(password, args)
        self.assertTrue(check_password_hash(args[5], password))

    def test_hashes_and_upgrade_of_legacy_password(self):
        password = secrets.token_urlsafe(20)
        stored = generate_password_hash(password)
        account = {"password": stored, "passenger_id": 27}
        check = self.module.passenger_password_valid
        self.assertTrue(check(account, password))
        self.assertFalse(check(account, stored))
        account["password"] = password
        self.assertFalse(check(account, secrets.token_urlsafe(20)))
        self.db.commit.assert_not_called()
        self.cursor.rowcount = 1
        self.assertTrue(check(account, password))
        _, args = self.cursor.execute.call_args.args
        self.assertTrue(check_password_hash(args[0], password))
        self.assertEqual(args[1], 27)
        self.db.commit.assert_called_once()

    def test_recovery_uses_mock_email_and_consumes_code(self):
        self.cursor.fetchone.return_value = {"passenger_id": 27}
        with patch.dict(self.module.app.config, MAIL_USERNAME="mail@example.invalid",
                        MAIL_PASSWORD=secrets.token_hex(16)), patch.object(self.module.mail, "send") as send:
            result = self.client.post("/forgot_password", data={"email": "passenger@example.invalid"})
        self.assertEqual(result.location, "/verify_otp")
        code = re.search(r"\b\d{6}\b", send.call_args.args[0].body).group()
        _, (_, challenge, digest) = self.cursor.execute.call_args.args
        self.assertNotEqual(code, digest)
        self.assertEqual(digest, self.module.reset_digest(challenge, code))
        with self.client.session_transaction() as session:
            self.assertNotIn("otp_code", session)
            self.assertEqual(session["reset_challenge"], challenge)
        self.cursor.fetchone.return_value = {"passenger_id": 27, "code_digest": digest}
        new_password = secrets.token_urlsafe(20)
        result = self.client.post("/verify_otp", data={"otp": code, "new_password": new_password})
        self.assertTrue(result.location.startswith("/login"))
        update, args = self.cursor.execute.call_args_list[-2].args
        self.assertIn("UPDATE passenger SET password", update)
        self.assertTrue(check_password_hash(args[0], new_password))
        self.assertIn("DELETE FROM password_reset", self.cursor.execute.call_args.args[0])
        self.assertTrue(self.client.get("/verify_otp").location.startswith("/forgot_password"))


if __name__ == "__main__":
    unittest.main()
