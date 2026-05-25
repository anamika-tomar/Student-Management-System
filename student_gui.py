import mysql.connector
import tkinter as tk
from tkinter import ttk, messagebox

conn = mysql.connector.connect(
    host = "localhost",
    user = "root",
    password = "1234",
    database = "student_db"
)

cursor = conn.cursor()

root = tk.Tk()
root.title("Student Management System ")
root.geometry("800x500")

title = tk.Label(root,text = "Student Management System", font=("Arial",20,"bold"))
title.pack(pady=10)



form_frame = tk.Frame(root)
form_frame.pack(pady=10)

tk.Label(form_frame, text="Name").grid(row=0, column=0, padx=10, pady=5)
name_entry = tk.Entry(form_frame)
name_entry.grid(row=0, column=1, padx=10, pady=5)

tk.Label(form_frame, text="Age").grid(row=1, column=0, padx=10, pady=5)
age_entry = tk.Entry(form_frame)
age_entry.grid(row=1, column=1, padx=10, pady=5)

tk.Label(form_frame, text="Course").grid(row=2, column=0, padx=10, pady=5)
course_entry = tk.Entry(form_frame)
course_entry.grid(row=2, column=1, padx=10, pady=5)

tk.Label(form_frame, text="Email").grid(row=3, column=0, padx=10, pady=5)
email_entry = tk.Entry(form_frame)
email_entry.grid(row=3, column=1, padx=10, pady=5)

def add_student():
    name = name_entry.get()
    age = age_entry.get()
    course = course_entry.get()
    email = email_entry.get()

    query = "INSERT INTO students (name, age, course, email) VALUES (%s, %s, %s, %s)"
    values = (name, age, course, email)

    cursor.execute(query, values)
    conn.commit()

    messagebox.showinfo("Success", "Student added successfully!")

add_button = tk.Button(root, text="Add Student", command=add_student)
add_button.pack(pady=10)

columns = ("ID", "Name", "Age", "Course", "Email")

student_table = ttk.Treeview(root, columns=columns, show="headings")

for col in columns:
    student_table.heading(col, text=col)
    student_table.column(col, width=140)

student_table.pack(pady=10)

def view_students():
    for row in student_table.get_children():
        student_table.delete(row)

    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    for record in records:
        student_table.insert("", tk.END, values=record)

view_button = tk.Button(root, text="View Students", command=view_students)
view_button.pack(pady=5)

def search_student():
    search_name = name_entry.get()

    for row in student_table.get_children():
        student_table.delete(row)

    query = "SELECT * FROM students WHERE name LIKE %s"
    value = ("%" + search_name + "%",)

    cursor.execute(query, value)
    records = cursor.fetchall()

    for record in records:
        student_table.insert("", tk.END, values=record)

search_button = tk.Button(root, text="Search Student", command=search_student)
search_button.pack(pady=5)

def delete_student():

    selected_item = student_table.selection()

    if not selected_item:

        messagebox.showwarning(
            "Warning",
            "Please select a student"
        )

        return

    student_id = student_table.item(
        selected_item
    )['values'][0]

    query = "DELETE FROM students WHERE id = %s"

    value = (student_id,)

    cursor.execute(query, value)

    conn.commit()

    messagebox.showinfo(
        "Success",
        "Student deleted successfully!"
    )

    view_students()

delete_button = tk.Button(
    root,
    text="Delete Student",
    command=delete_student
)

delete_button.pack(pady=5)

def update_student():

    selected_item = student_table.selection()

    if not selected_item:
        messagebox.showwarning("Warning", "Please select a student")
        return

    student_id = student_table.item(selected_item)['values'][0]

    name = name_entry.get()
    age = age_entry.get()
    course = course_entry.get()
    email = email_entry.get()

    if name == "" or age == "" or course == "" or email == "":
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    if not age.isdigit():
        messagebox.showwarning("Warning", "Age must be a number")
        return

    query = """
    UPDATE students
    SET name=%s, age=%s, course=%s, email=%s
    WHERE id=%s
    """

    values = (name, age, course, email, student_id)

    cursor.execute(query, values)
    conn.commit()

    messagebox.showinfo("Success", "Student updated successfully!")

    view_students()
update_button = tk.Button(
    root,
    text="Update Student",
    command=update_student
)

update_button.pack(pady=5)

root.mainloop()