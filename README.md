# BookVault — Django Book Catalog

A complete Django book catalog application using SQLite.

## Features
- Homepage and responsive book catalog
- Create, read, update, and delete books
- Upload and display book cover images
- Search by title or author
- Delete confirmation page
- SQLite database (Django's default)

## Requirements
- Python 3.10+
- pip

## Setup (Windows PowerShell)

```powershell
cd P_Lastname
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
py manage.py migrate
py manage.py runserver
```

Open http://127.0.0.1:8000/

## Setup (macOS/Linux)

```bash
cd P_Lastname
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Optional admin account

```bash
python manage.py createsuperuser
```

Then visit http://127.0.0.1:8000/admin/

## Notes
- The SQLite database file (`db.sqlite3`) is created automatically after migrations.
- Uploaded images are stored in the `media/` directory.
- Bootstrap 5 is loaded from its official CDN, so an internet connection is needed for Bootstrap styling.
