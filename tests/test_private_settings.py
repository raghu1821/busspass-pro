"""Offline checks. No real database, account, mail server or .env file is used."""
import importlib
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

from werkzeug.security import check_password_hash

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
with patch("dotenv.load_dotenv"):
    import settings
    import manage_admin


class PrivateSettingsTests(unittest.TestCase):
    def setUp(self):
        env = patch.dict(os.environ, {}, clear=True)
        env.start()
        self.addCleanup(env.stop)

    def test_settings_do_not_fall_back_to_credentials(self):
        for name in ("DB_HOST", "DB_USER", "DB_PASSWORD", "DB_NAME", "SECRET_KEY"):
            with self.assertRaisesRegex(RuntimeError, name):
                settings.required_setting(name)
            os.environ[name] = "   "
            with self.assertRaisesRegex(RuntimeError, name):
                settings.required_setting(name)
            os.environ[name] = "offline-" + name
        self.assertEqual(settings.database_config()["password"], os.environ["DB_PASSWORD"])
        self.assertEqual(settings.database_config()["port"], 3306)

    def test_schema_is_for_empty_databases_only(self):
        sql = (Path(settings.__file__).parent / "bus.sql").read_text(encoding="utf-8")
        self.assertEqual(sql.count("CREATE TABLE"), 6)
        self.assertNotRegex(sql, r"(?im)^\s*(?:INSERT|DELETE|UPDATE|USE|DROP)\b")

    @patch("mysql.connector.connect")
    def test_create_and_login_without_real_database(self, connect):
        import secrets
        os.environ.update({key: secrets.token_hex(16) for key in
                           ("DB_HOST", "DB_USER", "DB_PASSWORD", "DB_NAME", "SECRET_KEY")})
        password = secrets.token_urlsafe(24)
        db = connect.return_value
        cursor = db.cursor.return_value
        cursor.fetchall.return_value = []
        with patch("builtins.input", return_value="demo"), patch.object(
                manage_admin, "getpass", return_value=password):
            manage_admin.main()
        query, values = cursor.execute.call_args.args
        self.assertIn("INSERT INTO admin", query)
        self.assertNotIn(password, query)
        self.assertTrue(check_password_hash(values[1], password))
        db.commit.assert_called_once()

        # Simulate a fresh connection for Flask's startup checks.
        connect.return_value = MagicMock()
        module = importlib.import_module("app")
        client = module.app.test_client()
        self.assertEqual(client.get("/").status_code, 200)
        self.assertEqual(client.get("/admin_login").status_code, 200)
        db_cursor = connect.return_value.cursor.return_value
        for stored, supplied, success in [
            (password, password, False),
            (values[1], values[1], False),
            (values[1], password, True),
        ]:
            db_cursor.fetchone.return_value = {"username": "demo", "password": stored}
            response = client.post("/admin_login", data={"username": "demo", "password": supplied})
            self.assertEqual(response.status_code, 302)
            self.assertEqual(response.location == "/admin", success)

    @patch("manage_admin.database_config", return_value={})
    @patch("mysql.connector.connect")
    def test_reset_needs_confirmation(self, connect, config):
        import secrets
        db = connect.return_value
        db.cursor.return_value.fetchall.return_value = [(7,)]
        with patch("builtins.input", side_effect=["demo", "cancel"]), patch.object(
                manage_admin, "getpass", return_value=secrets.token_urlsafe(20)):
            with self.assertRaises(SystemExit):
                manage_admin.main()
        db.commit.assert_not_called()
        db.close.assert_called_once()


if __name__ == "__main__":
    unittest.main()
