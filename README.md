# 📝 Flask To-Do App with SQLite3

A simple web application to manage a to-do list. Users can add tasks, mark them as completed, and delete tasks. Built with **Flask** and **SQLite3**.

---

## 🚀 Features

* Add a new task
* View all tasks
* Mark a task as completed or incomplete
* Delete a task
* Persistent storage using SQLite3

---

## 🛠️ Tech Stack

* **Backend:** Python, Flask
* **Database:** SQLite3
* **Frontend:** HTML, Jinja2 templates, Bootstrap (optional)

---

## 📁 Project Structure

```text
flask_todo_app/
│
├── app.py                 # Main Flask application
├── database.py            # Database helper functions
├── requirements.txt       # Python dependencies
│
├── templates/             # HTML templates
│   ├── base.html          # Base template with common layout
│   ├── index.html         # Homepage showing all tasks
│   └── add_task.html      # Form to add a new task
│
└── README.md              # Project documentation
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone or Create the Project Folder

```bash
mkdir flask_todo_app
cd flask_todo_app
```

---

### 2️⃣ Create a Virtual Environment (Optional but Recommended)

#### ▶️ On Windows (PowerShell)

```bash
python -m venv venv
venv\Scripts\Activate
```

#### ▶️ On macOS/Linux

```bash
python -m venv venv
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Run the Application

```bash
python app.py
```

---

### 5️⃣ Open in Browser

```
http://127.0.0.1:5000
```

---

## 🗄️ Database

* Uses **SQLite3** (no external setup required)
* Database file is created automatically on first run

---

## 💡 Notes

* Ensure your virtual environment is activated before running the app
* If using Windows PowerShell and facing execution issues:

```bash
Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## ✨ Future Improvements

* User authentication
* Task categories
* Due dates and reminders
* REST API support

---

## 👨‍💻 Author

Aman Patel

---
