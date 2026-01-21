import tkinter as tk
from tkinter import messagebox
import os

# ---------------- LOGIN WINDOW ----------------

def check_login():
    username = entry_user.get()
    password = entry_pass.get()

    if username == "1" and password == "1":
        login_window.withdraw()   # hide login
        open_main_app()
    else:
        messagebox.showerror("Login Failed", "Invalid Username or Password")


login_window = tk.Tk()
login_window.title("Login")
login_window.geometry("350x250")
login_window.resizable(False, False)

tk.Label(login_window, text="Login Page", font=("Arial", 16, "bold"), fg="blue").pack(pady=10)

frame = tk.Frame(login_window)
frame.pack(pady=20)

tk.Label(frame, text="Username").grid(row=0, column=0, pady=5, sticky="w")
entry_user = tk.Entry(frame, width=25)
entry_user.grid(row=0, column=1, pady=5)

tk.Label(frame, text="Password").grid(row=1, column=0, pady=5, sticky="w")
entry_pass = tk.Entry(frame, width=25, show="*")
entry_pass.grid(row=1, column=1, pady=5)

tk.Button(login_window, text="Login", width=15, command=check_login).pack(pady=10)

# ---------------- MAIN APPLICATION ----------------

def open_main_app():
    global entry_roll, entry_name, entry_marks, text_area, students

    students = {}

    # -------- Load saved data --------
    if os.path.exists("students.txt"):
        with open("students.txt", "r") as file:
            for line in file:
                roll, name, marks, grade = line.strip().split(",")
                students[roll] = {
                    "Name": name,
                    "Marks": marks,
                    "Grade": grade
                }

    def calculate_grade(marks):
        marks = int(marks)
        if marks >= 90:
            return "A"
        elif marks >= 75:
            return "B"
        elif marks >= 50:
            return "C"
        else:
            return "Fail"

    def add_student():
        roll = entry_roll.get()
        name = entry_name.get()
        marks = entry_marks.get()

        if roll == "" or name == "" or marks == "":
            messagebox.showwarning("Input Error", "All fields are required")
            return

        if not marks.isdigit():
            messagebox.showerror("Invalid Input", "Marks must be numeric")
            return

        if roll in students:
            messagebox.showerror("Duplicate", "Roll number already exists")
            return

        grade = calculate_grade(marks)
        students[roll] = {"Name": name, "Marks": marks, "Grade": grade}

        messagebox.showinfo("Success", "Student Added Successfully")
        entry_roll.delete(0, tk.END)
        entry_name.delete(0, tk.END)
        entry_marks.delete(0, tk.END)

    def view_students():
        text_area.delete("1.0", tk.END)
        if not students:
            text_area.insert(tk.END, "No records found")
            return

        for roll, data in students.items():
            text_area.insert(
                tk.END,
                f"Roll No : {roll}\n"
                f"Name    : {data['Name']}\n"
                f"Marks   : {data['Marks']}\n"
                f"Grade   : {data['Grade']}\n"
                f"----------------------------\n"
            )

    def delete_student():
        roll = entry_roll.get()
        if roll in students:
            del students[roll]
            messagebox.showinfo("Deleted", "Student record deleted")
            view_students()
        else:
            messagebox.showerror("Error", "Roll number not found")

    def save_data():
        with open("students.txt", "w") as file:
            for roll, data in students.items():
                file.write(f"{roll},{data['Name']},{data['Marks']},{data['Grade']}\n")
        messagebox.showinfo("Saved", "Data saved successfully")

    root = tk.Toplevel(login_window)
    root.title("Student Management System")
    root.geometry("520x580")
    root.resizable(False, False)

    tk.Label(
        root,
        text="Student Management System",
        font=("Arial", 18, "bold"),
        fg="blue"
    ).pack(pady=10)

    input_frame = tk.LabelFrame(root, text="Student Details", padx=20, pady=15)
    input_frame.pack(padx=20, pady=10, fill="x")

    tk.Label(input_frame, text="Roll No").grid(row=0, column=0, sticky="w", pady=5)
    entry_roll = tk.Entry(input_frame, width=30)
    entry_roll.grid(row=0, column=1, pady=5)

    tk.Label(input_frame, text="Name").grid(row=1, column=0, sticky="w", pady=5)
    entry_name = tk.Entry(input_frame, width=30)
    entry_name.grid(row=1, column=1, pady=5)

    tk.Label(input_frame, text="Marks").grid(row=2, column=0, sticky="w", pady=5)
    entry_marks = tk.Entry(input_frame, width=30)
    entry_marks.grid(row=2, column=1, pady=5)

    button_frame = tk.Frame(root)
    button_frame.pack(pady=10)

    tk.Button(button_frame, text="Add Student", width=15, command=add_student).grid(row=0, column=0, padx=5)
    tk.Button(button_frame, text="View Students", width=15, command=view_students).grid(row=0, column=1, padx=5)
    tk.Button(button_frame, text="Delete Student", width=15, command=delete_student).grid(row=0, column=2, padx=5)

    tk.Button(root, text="Save Data", width=20, command=save_data).pack(pady=5)

    output_frame = tk.LabelFrame(root, text="Student Records", padx=10, pady=10)
    output_frame.pack(padx=20, pady=10, fill="both", expand=True)

    scrollbar = tk.Scrollbar(output_frame)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    text_area = tk.Text(output_frame, yscrollcommand=scrollbar.set)
    text_area.pack(fill="both", expand=True)
    scrollbar.config(command=text_area.yview)


login_window.mainloop()
