# Local setup

Use Python 3.11 and a MySQL-compatible database. Work with a separate development database and fictional passenger records.

1. Create and activate a virtual environment in the repository root. Run `python -m pip install -r requirements.txt`.
2. Create an empty database with a dedicated user. Select that database in your MySQL client, then import `bus.sql` once. The schema creates six tables. It does not create an administrator.
3. Supply the settings below in your deployment service or a local, ignored `.env` file at the repository root. Never commit the file or copy production credentials into a test environment.
4. Run `python manage_admin.py` to provision an administrator. Enter the username and a new password when prompted. The tool stores a password hash. It asks for confirmation before resetting an existing account.
5. Run `python -m flask --app app run` and open [the local application](http://127.0.0.1:5000/). Add routes in the admin panel before testing the passenger flow.

## Settings

| Name | Purpose |
| --- | --- |
| `DB_HOST`, `DB_NAME`, `DB_USER`, `DB_PASSWORD` | Connection details for the selected database. All four are required. |
| `DB_PORT` | Optional database port. The default is 3306. |
| `SECRET_KEY` | A unique random Flask signing key. Set it once per environment and share it only among workers of the same deployment. |
| `APP_URL` | Set this to the application origin for QR verification links. For local use set it to the local application address. |
| `MAIL_USER`, `MAIL_PASS` | Required for email recovery. Without these settings, password reset stays unavailable. |

## Upgrading an existing deployment

Back up the database first. Keep the existing database and set all required configuration before restarting. Do not reimport the schema. If the administrator password column is shorter than 255 characters, increase its capacity to `VARCHAR(255)` before resetting accounts.

Administrator sign-in now accepts Werkzeug password hashes only. Use `python manage_admin.py` to reset any legacy plaintext administrator account. Disable unused accounts. Rotate previously committed database passwords, login passwords and signing keys through their respective providers. Replacing the signing key invalidates existing sessions.

On startup, the app checks the passenger password column, adds missing passenger ID columns and creates the feedback and password recovery tables as needed. It links older requests only when the name matches one passenger. Review unmatched records and namesakes manually against your original records. Do not assign a request by guesswork.

New and changed passenger passwords are hashed. A successful sign-in also upgrades a legacy plaintext password. Reset exposed passwords immediately, even if the account has since signed in. Email recovery codes expire after ten minutes and allow five attempts.

## Offline tests

Run `python -m unittest discover -s tests -v` from the project root after installing the dependencies. The tests simulate database and email calls. They do not require production settings.

The screenshot utility in `docs` is optional. Use disposable local accounts only. It reads passenger, active-pass, student and administrator logins from the `DEMO_` settings named in that script. Check every screenshot for personal data before publishing it.
