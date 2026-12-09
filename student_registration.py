
import tkinter as tk
from tkinter import messagebox, ttk

students = []

def register_student():
    name = name_entry.get()
    roll = roll_entry.get()
    department = dept_entry.get()
    email = email_entry.get()

    if not name or not roll or not department or not email:
        messagebox.showwarning("Warning", "Please fill all fields!")
        return

    student = {
        "Name": name,
        "Roll Number": roll,
        "Department": department,
        "Email": email
    }

    students.append(student)

    messagebox.showinfo("Success", "Student registered successfully!")

    name_entry.delete(0, tk.END)
    roll_entry.delete(0, tk.END)
    dept_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)

    display_students()


def display_students():
    for row in table.get_children():
        table.delete(row)

    for student in students:
        table.insert("", tk.END, values=(
            student["Name"],
            student["Roll Number"],
            student["Department"],
            student["Email"]
        ))


root = tk.Tk()
root.title("Student Registration System")
root.geometry("850x600")
root.configure(bg="#eef2f7")

title = tk.Label(
    root,
    text="STUDENT REGISTRATION SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#1e3a5f",
    fg="white",
    pady=20
)
title.pack(fill="x")

form = tk.Frame(root, bg="white", padx=30, pady=20)
form.pack(pady=25, padx=40, fill="x")

def create_field(label, row):
    tk.Label(
        form, text=label,
        font=("Arial", 11, "bold"),
        bg="white"
    ).grid(row=row, column=0, sticky="w", pady=10)

    entry = tk.Entry(form, font=("Arial", 11), width=40)
    entry.grid(row=row, column=1, padx=20, pady=10)
    return entry


name_entry = create_field("Student Name:", 0)
roll_entry = create_field("Roll Number:", 1)
dept_entry = create_field("Department:", 2)
email_entry = create_field("Email Address:", 3)

register_btn = tk.Button(
    form,
    text="Register Student",
    command=register_student,
    bg="#2563eb",
    fg="white",
    font=("Arial", 11, "bold"),
    padx=15,
    pady=8
)
register_btn.grid(row=4, column=1, pady=15)

tk.Label(
    root,
    text="REGISTERED STUDENTS",
    font=("Arial", 15, "bold"),
    bg="#eef2f7"
).pack(pady=5)

columns = ("Name", "Roll Number", "Department", "Email")

table = ttk.Treeview(
    root,
    columns=columns,
    show="headings",
    height=7
)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=180)

table.pack(padx=30, pady=10, fill="both", expand=True)

root.mainloop()
