"""Create or reset one administrator using an interactive password prompt."""
from getpass import getpass

import mysql.connector
from werkzeug.security import generate_password_hash

from settings import database_config


def main():
    username = input("Administrator username: ").strip()
    if not username or len(username) > 100:
        raise SystemExit("Enter a username of 1–100 characters.")
    password = getpass("New administrator password: ")
    if len(password) < 12 or password != getpass("Confirm password: "):
        raise SystemExit("Use at least 12 characters and enter the same password twice.")

    password_hash = generate_password_hash(password)
    db = mysql.connector.connect(**database_config())
    try:
        cursor = db.cursor()
        cursor.execute("SELECT admin_id FROM admin WHERE username = %s", (username,))
        rows = cursor.fetchall()
        if len(rows) > 1:
            raise SystemExit("Multiple accounts share this username. Resolve duplicates first.")
        if rows and input("Reset this existing account? Type RESET to continue: ") != "RESET":
            raise SystemExit("No account changed.")
        if rows:
            cursor.execute("UPDATE admin SET password = %s WHERE admin_id = %s",
                           (password_hash, rows[0][0]))
        else:
            cursor.execute("INSERT INTO admin (username, password) VALUES (%s, %s)",
                           (username, password_hash))
        db.commit()
        print("Administrator saved.")
    finally:
        db.close()


if __name__ == "__main__":
    main()
