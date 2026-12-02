# Community Library & Book Exchange Hub

A Django full-stack academic book lending and swap application for a postgraduate student housing community.

## Features
- Public showcase homepage and searchable book catalog
- Validated book forms (ISBN-10/ISBN-13 checksum, title, author, edition, copy count, availability)
- Authenticated create/read/update/delete; only the listing owner can edit or delete
- Signup, login, logout and profile avatar upload/update
- Avatar extension and 2 MB size validation
- Borrow/swap inquiry form
- Catalog pagination (6 books per page), including invalid/out-of-range page handling
- Django admin

## 1. Run in VS Code (Windows PowerShell)

Open this folder in VS Code, then in Terminal:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py makemigrations library
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/

If PowerShell blocks activation, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations library
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Admin: http://127.0.0.1:8000/admin/

## 2. Important demo sequence
1. Sign up as Resident A.
2. Add a book using a valid ISBN, e.g. `9780306406157`.
3. Open the book details and demonstrate edit/delete as its owner.
4. Sign up in another browser/private window as Resident B.
5. Browse the book catalog and send a borrow/swap inquiry.
6. Update the profile avatar with a JPG/PNG below 2 MB.
7. Add more than six books to demonstrate pagination.
8. Visit `/admin/` to show database records.

## 3. Git version control

Create a repository on GitHub (do not upload your local `db.sqlite3`, `media/`, or virtual environment).

```bash
git init
git add .
git commit -m "Initial Django project and application structure"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/community-library-hub.git
git push -u origin main

git checkout -b feature/book-crud
# Make and test CRUD changes, then:
git add .
git commit -m "Add owner-protected book CRUD"
git push -u origin feature/book-crud

git checkout main
git merge feature/book-crud
git push origin main

git checkout -b feature/auth-profiles
# Make and test profile/auth changes, then:
git add .
git commit -m "Add authentication and validated profile avatars"
git push -u origin feature/auth-profiles
```

Continue with separate commits for pagination, styling, and deployment configuration. Use meaningful messages and push branches to GitHub. Do not create fake commits or rewrite history to misrepresent development.

## 4. Deploy on PythonAnywhere

PythonAnywhere deployment interface can change. The following is the standard manual deployment workflow.

### A. Upload/clone project
1. Create a PythonAnywhere account and open its **Consoles** tab.
2. Start a Bash console.
3. Clone your GitHub repository:

```bash
cd ~
git clone https://github.com/YOUR-USERNAME/community-library-hub.git
cd community-library-hub
```

### B. Create virtual environment and install dependencies

Choose a Python version available in your PythonAnywhere account (for example Python 3.12). The version used to create the environment must match the version selected for the web app.

```bash
mkvirtualenv --python=/usr/bin/python3.12 bookexchange-venv
workon bookexchange-venv
pip install -r requirements.txt
```

If your account offers a different Python version, replace `python3.12` with that available version.

### C. Configure persistent directories and production environment

Replace `YOUR-USERNAME` with your actual PythonAnywhere username:

```bash
mkdir -p /home/YOUR-USERNAME/book-exchange-data/media
```

For a simple practical deployment, edit `book_exchange/settings.py` and set:

```python
DEBUG = False
ALLOWED_HOSTS = ["YOUR-USERNAME.pythonanywhere.com"]
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": "/home/YOUR-USERNAME/book-exchange-data/db.sqlite3",
    }
}
MEDIA_ROOT = "/home/YOUR-USERNAME/book-exchange-data/media"
```

Also replace `SECRET_KEY` with a long private random value. Do not publish it in GitHub. A stronger setup is to read it from environment variables; this project already supports `DJANGO_SECRET_KEY`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS`, `DB_NAME`, and `MEDIA_ROOT`.

You can set environment variables in your WSGI file before Django is loaded, for example:

```python
import os
os.environ["DJANGO_SECRET_KEY"] = "PUT-A-LONG-RANDOM-SECRET-HERE"
os.environ["DJANGO_DEBUG"] = "False"
os.environ["DJANGO_ALLOWED_HOSTS"] = "YOUR-USERNAME.pythonanywhere.com"
os.environ["DB_NAME"] = "/home/YOUR-USERNAME/book-exchange-data/db.sqlite3"
os.environ["MEDIA_ROOT"] = "/home/YOUR-USERNAME/book-exchange-data/media"
```

Never commit real production secrets.

### D. Create the PythonAnywhere web app
1. Open the **Web** tab.
2. Click **Add a new web app**.
3. Choose **Manual configuration** (not the Django wizard).
4. Select the same Python version as your virtual environment.
5. In the Virtualenv field enter:
   `/home/YOUR-USERNAME/.virtualenvs/bookexchange-venv`
6. Open the WSGI configuration file linked on the Web tab. Replace its Django section with:

```python
import os
import sys

path = "/home/YOUR-USERNAME/community-library-hub"
if path not in sys.path:
    sys.path.insert(0, path)

os.environ["DJANGO_SETTINGS_MODULE"] = "book_exchange.settings"
os.environ["DJANGO_SECRET_KEY"] = "PUT-A-LONG-RANDOM-SECRET-HERE"
os.environ["DJANGO_DEBUG"] = "False"
os.environ["DJANGO_ALLOWED_HOSTS"] = "YOUR-USERNAME.pythonanywhere.com"
os.environ["DB_NAME"] = "/home/YOUR-USERNAME/book-exchange-data/db.sqlite3"
os.environ["MEDIA_ROOT"] = "/home/YOUR-USERNAME/book-exchange-data/media"

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

Replace every `YOUR-USERNAME` and the secret value. Keep the rest of the WSGI file only if it does not conflict with this Django application setup.

### E. Migrate database and collect static files

In the Bash console:

```bash
cd ~/community-library-hub
workon bookexchange-venv
python manage.py makemigrations library
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic --noinput
```

### F. Configure static and media files
On the PythonAnywhere **Web** tab, add these mappings:

| URL | Directory |
|---|---|
| `/static/` | `/home/YOUR-USERNAME/community-library-hub/staticfiles` |
| `/media/` | `/home/YOUR-USERNAME/book-exchange-data/media` |

Use the exact absolute paths for your account. Media files contain user uploads; serve them as static files only for this small educational project and do not use this approach for sensitive uploads.

### G. Reload and test
Click **Reload** on the Web tab. Visit:

`https://YOUR-USERNAME.pythonanywhere.com/`

Test signup, login, add/edit/delete, profile upload, inquiry and pagination. If the site shows an error, open the Web tab's **Error log** and **Server log**. Common issues are an incorrect virtualenv path, WSGI path, ALLOWED_HOSTS, missing migrations, or missing static/media mappings.

## 5. Updating the live site after a Git push

```bash
cd ~/community-library-hub
git pull origin main
workon bookexchange-venv
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
```

Then click **Reload** on the PythonAnywhere Web tab.

## Notes for the practical examination
- Local development defaults to DEBUG=True and local SQLite/media folders.
- PythonAnywhere production must use DEBUG=False and your actual domain in ALLOWED_HOSTS.
- Keep the production database and media directory outside the Git repository so they persist across code updates.
- For a larger production system, use a managed database and a dedicated media storage service.
- The inquiry is saved in the database as a `BookRequest`; this educational version does not include email notifications or a chat system.
