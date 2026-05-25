# Student Management System

A GUI-based Student Management System built using Python, Tkinter, and MySQL.

---

## Features

- Add Student
- View Students
- Search Student
- Update Student
- Delete Student
- MySQL Database Integration
- Input Validation

---

## Technologies Used

- Python
- Tkinter
- MySQL

---

## How to Run

### Install library

```bash
pip install mysql-connector-python
```

### Create Database

```sql
CREATE DATABASE student_db;

USE student_db;

CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    course VARCHAR(100),
    email VARCHAR(100)
);
```

### Run Project

```bash
python student_gui.py
```

---

## Created By

Anamika Tomar