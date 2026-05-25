import mysql.connector
import tkinter as tk
from tkinter import ttk,messagebox

conn = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    password = '1234',
    database = 'student_db'
)

cursor = conn.cursor()
print('Databse connected successfully....')

def add_student():
    name = input("Enter Student name: ")
    age = int(input("Enter age: "))
    course = input("Enter Course: ")
    email = input("Enter Email: ")

    query = "insert into students (name,age,course,email) values (%s,%s,%s,%s)"
    values=(name,age,course,email)

    cursor.execute(query,values)
    conn.commit()

    print("Student added successfully..")

def view_students():
    query = "select * from students"
    cursor.execute(query)
    students = cursor.fetchall()
    print("\nStudent Records:\n")

    for student in students:
        print(student)

def delete_student():
    student_id = input("Enter Student ID to delete: ")
    query = "delete from students where id = %s"
    value = (student_id,)
    cursor.execute(query, value)
    conn.commit()
    print("Student deleted successfully!")

def update_student():
    student_id = input("Enter Student ID to update: ")
    new_course = input("Enter new course:")

    query = "update students set course=%s where id=%s"

    values = (new_course,student_id)
    cursor.execute(query,values)
    conn.commit()
    print("Student updated successfuly..")

def search_student():
    name = input("Enter student name to search: ")
    query = "select * from students where name like %s"
    value = ("%" + name + "%",)
    cursor.execute(query,value)
    students = cursor.fetchall()

    if students:
        print("\nSearch Results:\n")
        for student in students:
            print(student)  
    else:
        print("No student found!")

while True:
    print("\n==== Student Management System =====")

    print("1. Add Student")
    print("2. View Students")
    print("3. Delete Student")
    print("4. Update Student")
    print("5. Search Student")
    print("6. Exit")

    choice = input("Enter Your Choice: ")

    if choice == '1':
        add_student()
    elif choice == '2':
        view_students()
    elif choice == '3':
        delete_student()
    elif choice =='4':
        update_student()
    elif choice == '5':
        search_student()
    elif choice == '6':
        print("Exiting program!")
        break
    else:
        print("Invalid Choice!")

