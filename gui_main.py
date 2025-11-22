import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from database import create_connection, create_table
from student import StudentManager

class StudentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("1000x600")
        
        # Database Setup
        self.conn = create_connection()
        if self.conn:
            create_table(self.conn)
            self.manager = StudentManager(self.conn)
        else:
            messagebox.showerror("Error", "Could not connect to database")
            self.root.destroy()
            return

        # Variables
        self.id_var = tk.StringVar()
        self.name_var = tk.StringVar()
        self.age_var = tk.StringVar()
        self.grade_var = tk.StringVar()
        self.email_var = tk.StringVar()

        # Layout
        self.create_widgets()
        self.view_students()

    def create_widgets(self):
        # --- Title ---
        title_lbl = tk.Label(self.root, text="Student Management System", font=("Arial", 24, "bold"), bg="#2c3e50", fg="white")
        title_lbl.pack(side=tk.TOP, fill=tk.X)

        # --- Main Frame ---
        main_frame = tk.Frame(self.root, bg="white")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # --- Left Frame (Form) ---
        form_frame = tk.LabelFrame(main_frame, text="Manage Students", font=("Arial", 14), bg="white", padx=20, pady=20)
        form_frame.place(x=10, y=10, width=350, height=500)

        tk.Label(form_frame, text="Name:", font=("Arial", 12), bg="white").grid(row=0, column=0, sticky="w", pady=10)
        tk.Entry(form_frame, textvariable=self.name_var, font=("Arial", 12), bd=2, relief="groove").grid(row=0, column=1, pady=10)

        tk.Label(form_frame, text="Age:", font=("Arial", 12), bg="white").grid(row=1, column=0, sticky="w", pady=10)
        tk.Entry(form_frame, textvariable=self.age_var, font=("Arial", 12), bd=2, relief="groove").grid(row=1, column=1, pady=10)

        tk.Label(form_frame, text="Grade:", font=("Arial", 12), bg="white").grid(row=2, column=0, sticky="w", pady=10)
        tk.Entry(form_frame, textvariable=self.grade_var, font=("Arial", 12), bd=2, relief="groove").grid(row=2, column=1, pady=10)

        tk.Label(form_frame, text="Email:", font=("Arial", 12), bg="white").grid(row=3, column=0, sticky="w", pady=10)
        tk.Entry(form_frame, textvariable=self.email_var, font=("Arial", 12), bd=2, relief="groove").grid(row=3, column=1, pady=10)

        # Buttons
        btn_frame = tk.Frame(form_frame, bg="white")
        btn_frame.grid(row=4, column=0, columnspan=2, pady=20)

        tk.Button(btn_frame, text="Add", command=self.add_student, width=10, bg="#27ae60", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=5, pady=5)
        tk.Button(btn_frame, text="Update", command=self.update_student, width=10, bg="#f39c12", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=1, padx=5, pady=5)
        tk.Button(btn_frame, text="Delete", command=self.delete_student, width=10, bg="#c0392b", fg="white", font=("Arial", 10, "bold")).grid(row=1, column=0, padx=5, pady=5)
        tk.Button(btn_frame, text="Clear", command=self.clear_form, width=10, bg="#7f8c8d", fg="white", font=("Arial", 10, "bold")).grid(row=1, column=1, padx=5, pady=5)

        # --- Right Frame (Table) ---
        table_frame = tk.Frame(main_frame, bg="white", bd=2, relief="groove")
        table_frame.place(x=380, y=10, width=580, height=500)

        scroll_x = tk.Scrollbar(table_frame, orient=tk.HORIZONTAL)
        scroll_y = tk.Scrollbar(table_frame, orient=tk.VERTICAL)
        
        self.student_table = ttk.Treeview(table_frame, columns=("ID", "Name", "Age", "Grade", "Email"), xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)
        
        self.student_table.heading("ID", text="ID")
        self.student_table.heading("Name", text="Name")
        self.student_table.heading("Age", text="Age")
        self.student_table.heading("Grade", text="Grade")
        self.student_table.heading("Email", text="Email")
        
        self.student_table.column("ID", width=40)
        self.student_table.column("Name", width=150)
        self.student_table.column("Age", width=50)
        self.student_table.column("Grade", width=80)
        self.student_table.column("Email", width=200)
        
        self.student_table['show'] = 'headings'
        self.student_table.pack(fill=tk.BOTH, expand=1)
        
        self.student_table.bind("<ButtonRelease-1>", self.get_cursor)

    def add_student(self):
        if self.name_var.get() == "" or self.age_var.get() == "":
            messagebox.showerror("Error", "Name and Age are required")
            return
        
        try:
            self.manager.add_student(
                self.name_var.get(),
                int(self.age_var.get()),
                self.grade_var.get(),
                self.email_var.get()
            )
            messagebox.showinfo("Success", "Student Added Successfully")
            self.clear_form()
            self.view_students()
        except ValueError:
            messagebox.showerror("Error", "Age must be a number")

    def view_students(self):
        rows = self.manager.view_all_students()
        self.student_table.delete(*self.student_table.get_children())
        if rows:
            for row in rows:
                self.student_table.insert('', tk.END, values=row)

    def get_cursor(self, event):
        cursor_row = self.student_table.focus()
        content = self.student_table.item(cursor_row)
        row = content['values']
        if row:
            self.id_var.set(row[0])
            self.name_var.set(row[1])
            self.age_var.set(row[2])
            self.grade_var.set(row[3])
            self.email_var.set(row[4])

    def update_student(self):
        if self.id_var.get() == "":
            messagebox.showerror("Error", "Select a student to update")
            return
        
        try:
            self.manager.update_student(
                int(self.id_var.get()),
                self.name_var.get(),
                int(self.age_var.get()),
                self.grade_var.get(),
                self.email_var.get()
            )
            messagebox.showinfo("Success", "Student Updated Successfully")
            self.clear_form()
            self.view_students()
        except ValueError:
             messagebox.showerror("Error", "Invalid input")

    def delete_student(self):
        if self.id_var.get() == "":
            messagebox.showerror("Error", "Select a student to delete")
            return
        
        self.manager.delete_student(int(self.id_var.get()))
        messagebox.showinfo("Success", "Student Deleted Successfully")
        self.clear_form()
        self.view_students()

    def clear_form(self):
        self.id_var.set("")
        self.name_var.set("")
        self.age_var.set("")
        self.grade_var.set("")
        self.email_var.set("")

if __name__ == "__main__":
    root = tk.Tk()
    app = StudentApp(root)
    root.mainloop()
