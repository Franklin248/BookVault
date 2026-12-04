# 📚 BookVault — Personal Book Catalog

A Django-based personal library management application designed to help readers organize, manage, and explore their book collections through a clean and elegant interface.

BookVault combines a warm beige aesthetic, dark mode, and smooth page transitions to create a comfortable and personalized reading space.

## ✨ Features

### 📖 Book Management
- Add new books to your personal library
- View detailed information about each book
- Edit existing book information
- Delete books with a confirmation page
- Upload and display book cover images

### 🔍 Search & Organization
- Search books by title or author
- Browse your personal book collection
- View book descriptions and additional details

### 🎨 Design & User Experience
- Elegant beige-inspired interface
- Light and dark theme toggle
- Smooth page transition animations
- Interactive hover effects
- Animated book detail navigation
- Responsive layout using Bootstrap 5
- Blurred book cover backgrounds on detail pages

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| SQLite | Database |
| HTML5 | Page structure |
| CSS3 | Styling and animations |
| Bootstrap 5 | Responsive layout |
| JavaScript | Interactive functionality |

## 🚀 Installation & Setup

### Requirements
- Python 3.10 or higher
- pip
- Git

### Windows (PowerShell)

Clone the repository:

```powershell
git clone https://github.com/Franklin248/BookVault.git
cd BookVault
```

Create and activate a virtual environment:

```powershell
py -m venv venv
venv\Scripts\Activate.ps1
```

Install the dependencies:

```powershell
pip install -r requirements.txt
```

Apply database migrations:

```powershell
py manage.py migrate
```

Start the development server:

```powershell
py manage.py runserver
```

Open your browser and visit:

http://127.0.0.1:8000/

### macOS / Linux

```bash
git clone https://github.com/Franklin248/BookVault.git
cd BookVault

python3 -m venv venv
source venv/bin/activate

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## ⚙️ Optional: Create an Admin Account

Create a Django superuser:

```powershell
py manage.py createsuperuser
```

Access the Django administration panel:

http://127.0.0.1:8000/admin/

## 📁 Project Structure

```text
BookVault/
│
├── books/
│   ├── migrations/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── myproject/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── static/
│   └── css/
│       └── style.css
│
├── templates/
│   ├── books/
│   └── base.html
│
├── manage.py
├── requirements.txt
└── README.md
```

## 📝 Notes

- The SQLite database (`db.sqlite3`) is generated automatically after running migrations.
- Uploaded book cover images are stored in the local `media/` directory.
- The `media/` directory and local database are excluded from Git.
- Bootstrap 5 is loaded through its official CDN, requiring an internet connection for Bootstrap styling.
- The Django development server is intended for local development, not production deployment.

## 👨‍💻 Author

**Franklin R. Saludes**

Developed as a personal Django project focused on backend development, database management, and frontend user experience.

---

*Every book has a story. Every reader has a journey.* 📚