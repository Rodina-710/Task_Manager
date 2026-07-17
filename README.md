# 📋 Task Manager System

A console-based **Task Manager** application built with **Python** that helps users organize and manage their daily tasks efficiently. The application stores data locally using **JSON file handling**, allowing tasks to persist between sessions without requiring a database.

This project was developed to practice Python fundamentals, object-oriented programming, file handling, and problem-solving while following a clean and modular project structure.

---

## ✨ Features

### Core Features

* ➕ Add new tasks
* 📄 View all tasks
* ✏️ Update existing tasks
* 🗑️ Delete tasks
* ✅ Mark tasks as completed

### Additional Features

* 🔍 Search tasks by title
* 📂 Categorize tasks
* ⚡ Set task priority (Low, Medium, High)
* 📅 Assign due dates
* 🕒 Automatically record creation dates
* 📊 View task statistics
* 🎨 Colored console output
* 📋 Display tasks in formatted tables
* ✔️ Input validation and error handling
* 💾 Automatic JSON data persistence

---

## 🛠️ Technologies Used

* Python 3
* JSON File Handling
* Object-Oriented Programming (OOP)
* `colorama`
* `tabulate`
* `datetime`
* `pathlib`

---

## 📁 Project Structure

```text
task-manager/
│
├── data/
│   └── tasks.json
│
├── models/
│   └── task.py
│
├── services/
│   ├── storage.py
│   └── task_manager.py
│
├── utils/
│   ├── display.py
│   └── validators.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/task-manager.git
```

### 2. Navigate to the project directory

```bash
cd task-manager
```

### 3. Install the required packages

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python main.py
```

---

## 💡 How It Works

When the application starts, it loads all saved tasks from `tasks.json`.

Users can interact with the application through a simple menu to:

* Create tasks
* Edit existing tasks
* Delete tasks
* Mark tasks as completed
* Search tasks
* Filter tasks
* View task statistics

All changes are automatically saved to the JSON file, ensuring that data is preserved after closing the application.

---

## 📷 Sample Menu

```text
============================================================
                 TASK MANAGER SYSTEM
============================================================

1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task as Completed
6. Search Tasks
7. Filter Tasks
8. Statistics
9. Exit

Enter your choice:
```

---

## 📊 Task Information

Each task contains the following information:

* ID
* Title
* Description
* Category
* Priority
* Status
* Creation Date
* Due Date

---

## 🎯 Learning Objectives

This project demonstrates practical knowledge of:

* Python Fundamentals
* Functions and Modular Programming
* Object-Oriented Programming
* File Handling
* JSON Data Storage
* Lists and Dictionaries
* Exception Handling
* Input Validation
* Console Application Development
* Clean Code Principles

---

## 🔮 Future Improvements

Some possible enhancements include:

* Export tasks to CSV
* Import tasks from CSV
* Sort tasks by priority or due date
* Overdue task detection
* Task reminders
* User authentication
* SQLite database integration
* Graphical User Interface (Tkinter or PyQt)
* Web application version using Flask or Django
* Unit testing with `pytest`

---

## 👩‍💻 Author

Developed as a Python console application to strengthen programming logic, software design, and file handling skills.

---

## 📄 License

This project is open for learning and educational purposes. You are free to modify, improve, and extend it.
