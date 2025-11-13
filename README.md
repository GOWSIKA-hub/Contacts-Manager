# Contacts Manager – Flask + SQLite

A simple, lightweight, and fully functional Contacts Manager web application built with Python, Flask, and SQLite. Perfect for learning or as a personal address book.


## Features

- Add, edit, and delete contacts
- Store name, phone, email, address, and notes
- Responsive web interface with Bootstrap 5
- SQLite database (no external server needed)
- Flash messages for user feedback
- Clean and well-structured code

---

## Project Structure
```
contacts_manager/
├── app.py                  
├── database.py             
├── schema.sql              
├── contacts.db            
├── templates/              
│   ├── base.html
│   ├── index.html
│   ├── add.html
│   └── edit.html
└── README.md              
```

---

## Requirements

- Python 3.8+
- Flask 3.x

---

## Quick Start

### 1. Clone or download the project
```bash
git clone <repo-link>
```

### 2. Install dependencies
```bash
pip install flask
```

### 3. Run the application
```bash
python app.py
```

### 4. Open your browser

Go to: [http://127.0.0.1:5000](http://127.0.0.1:5000)

The SQLite database `contacts.db` will be created automatically on first run.

---

## Customization Ideas

- Add search/filter functionality
- Export/import contacts (CSV)
- Add profile pictures
- User authentication
- Deploy to Render, Railway, Fly.io, or PythonAnywhere

---

### PythonAnywhere (Beginner-friendly)

1. Upload all files via the web interface
2. Open a Bash console
3. Run `python app.py`