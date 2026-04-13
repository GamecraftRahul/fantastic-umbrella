import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
import mysql.connector
from datetime import datetime

# -----------------------------
# DATABASE CONNECTION
# -----------------------------
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="RAHUL123",
        database="todo_app"
    )


# -----------------------------
# LOGIN & REGISTER WINDOW
# -----------------------------
class LoginRegisterWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("To-Do App - Login")
        self.root.geometry("600x450")
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.frame = ctk.CTkFrame(root, width=420, height=420, corner_radius=20)
        self.frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        title = ctk.CTkLabel(self.frame, text="TO-DO LOGIN", font=("Arial", 32, "bold"))
        title.pack(pady=20)

        self.username_entry = ctk.CTkEntry(self.frame, placeholder_text="Username", width=300,
                                           font=("Arial", 18))
        self.username_entry.pack(pady=15)

        self.password_entry = ctk.CTkEntry(self.frame, placeholder_text="Password", show="*", width=300,
                                           font=("Arial", 18))
        self.password_entry.pack(pady=15)

        login_btn = ctk.CTkButton(self.frame, text="Login", command=self.login,
                                  width=200, height=45, font=("Arial", 20))
        login_btn.pack(pady=10)

        register_btn = ctk.CTkButton(self.frame, text="Register", fg_color="gray20",
                                     command=self.open_register, width=200,
                                     height=45, font=("Arial", 20))
        register_btn.pack(pady=5)

    # -----------------------------
    def login(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        conn = connect_db()
        cur = conn.cursor()
        cur.execute("SELECT id FROM users WHERE username=%s AND password=%s",
                    (username, password))
        result = cur.fetchone()

        if result:
            user_id = result[0]
            messagebox.showinfo("Success", "Login Successful!")
            self.root.destroy()
            open_todo_window(user_id)
        else:
            messagebox.showerror("Error", "Invalid username or password")

        conn.close()

    # -----------------------------
    def open_register(self):
        RegisterWindow()


# -----------------------------
# REGISTER WINDOW
# -----------------------------
class RegisterWindow:
    def __init__(self):
        self.win = ctk.CTkToplevel()
        self.win.title("Register")
        self.win.geometry("600x450")

        frame = ctk.CTkFrame(self.win, width=420, height=420, corner_radius=20)
        frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        title = ctk.CTkLabel(frame, text="CREATE ACCOUNT", font=("Arial", 32, "bold"))
        title.pack(pady=20)

        self.username_entry = ctk.CTkEntry(frame, placeholder_text="Username", width=300,
                                           font=("Arial", 18))
        self.username_entry.pack(pady=15)

        self.password_entry = ctk.CTkEntry(frame, placeholder_text="Password", show="*", width=300,
                                           font=("Arial", 18))
        self.password_entry.pack(pady=15)

        btn = ctk.CTkButton(frame, text="Register", command=self.register,
                            width=200, height=45, font=("Arial", 20))
        btn.pack(pady=20)

    # -----------------------------
    def register(self):
        username = self.username_entry.get()
        password = self.password_entry.get()

        conn = connect_db()
        cur = conn.cursor()

        try:
            cur.execute("INSERT INTO users (username, password) VALUES (%s, %s)",
                        (username, password))
            conn.commit()
            messagebox.showinfo("Success", "Account created!")
            self.win.destroy()
        except:
            messagebox.showerror("Error", "Username already exists")

        conn.close()


# -----------------------------
# MAIN TODO WINDOW
# -----------------------------
class ToDoWindow:
    def __init__(self, user_id):
        self.user_id = user_id

        self.win = ctk.CTk()
        self.win.title("To-Do List")
        self.win.geometry("900x650")

        title = ctk.CTkLabel(self.win, text="YOUR TASKS", font=("Arial", 36, "bold"))
        title.pack(pady=15)

        # Task List Box
        self.task_list = tk.Listbox(self.win, width=80, height=15,
                                    font=("Arial", 18), selectmode=tk.SINGLE)
        self.task_list.pack(pady=20)

        # Buttons Frame
        btn_frame = ctk.CTkFrame(self.win, fg_color="transparent")
        btn_frame.pack()

        add_btn = ctk.CTkButton(btn_frame, text="Add Task", width=180, height=45,
                                font=("Arial", 20), command=self.add_task_window)
        add_btn.grid(row=0, column=0, padx=10)

        complete_btn = ctk.CTkButton(btn_frame, text="Mark Complete", width=180,
                                     height=45, font=("Arial", 20),
                                     command=self.mark_complete)
        complete_btn.grid(row=0, column=1, padx=10)

        delete_btn = ctk.CTkButton(btn_frame, text="Delete Task", width=180,
                                   height=45, font=("Arial", 20),
                                   fg_color="red", command=self.delete_task)
        delete_btn.grid(row=0, column=2, padx=10)

        self.load_tasks()
        self.win.mainloop()

    # -----------------------------
    def load_tasks(self):
        self.task_list.delete(0, tk.END)

        conn = connect_db()
        cur = conn.cursor()
        cur.execute("SELECT task, status, due_date FROM todos WHERE user_id=%s ORDER BY due_date ASC",
                    (self.user_id,))
        tasks = cur.fetchall()
        conn.close()

        for task, status, due in tasks:
            due_text = due.strftime("%Y-%m-%d %H:%M") if due else "No Due Date"
            self.task_list.insert(tk.END, f"{task}  |  {status}  |  Due: {due_text}")

    # -----------------------------
    def add_task_window(self):
        AddTaskWindow(self)

    # -----------------------------
    def mark_complete(self):
        selected = self.task_list.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Select a task")
            return

        index = selected[0]
        task_text = self.task_list.get(index).split("  |  ")[0]

        conn = connect_db()
        cur = conn.cursor()
        cur.execute("UPDATE todos SET status='Completed' WHERE user_id=%s AND task=%s",
                    (self.user_id, task_text))
        conn.commit()
        conn.close()

        self.load_tasks()

    # -----------------------------
    def delete_task(self):
        selected = self.task_list.curselection()
        if not selected:
            messagebox.showwarning("Warning", "Select a task")
            return

        index = selected[0]
        task_text = self.task_list.get(index).split("  |  ")[0]

        conn = connect_db()
        cur = conn.cursor()
        cur.execute("DELETE FROM todos WHERE user_id=%s AND task=%s",
                    (self.user_id, task_text))
        conn.commit()
        conn.close()

        self.load_tasks()


# -----------------------------
# ADD TASK WINDOW
# -----------------------------
class AddTaskWindow:
    def __init__(self, todo_window):
        self.todo = todo_window

        self.win = ctk.CTkToplevel()
        self.win.geometry("600x400")
        self.win.title("Add Task")

        title = ctk.CTkLabel(self.win, text="ADD NEW TASK", font=("Arial", 30, "bold"))
        title.pack(pady=20)

        self.task_entry = ctk.CTkEntry(self.win, placeholder_text="Task Name", width=400,
                                       font=("Arial", 20))
        self.task_entry.pack(pady=15)

        self.due_entry = ctk.CTkEntry(self.win, placeholder_text="Due Date (YYYY-MM-DD HH:MM)",
                                      width=400, font=("Arial", 20))
        self.due_entry.pack(pady=15)

        add_btn = ctk.CTkButton(self.win, text="Save Task", width=200, height=45,
                                font=("Arial", 20), command=self.save_task)
        add_btn.pack(pady=20)

    # -----------------------------
    def save_task(self):
        task = self.task_entry.get()
        due_date = self.due_entry.get()

        if not task:
            messagebox.showwarning("Warning", "Task cannot be empty")
            return

        try:
            due_parsed = datetime.strptime(due_date, "%Y-%m-%d %H:%M")
        except:
            due_parsed = None

        conn = connect_db()
        cur = conn.cursor()
        cur.execute("INSERT INTO todos (user_id, task, due_date) VALUES (%s, %s, %s)",
                    (self.todo.user_id, task, due_parsed))
        conn.commit()
        conn.close()

        self.todo.load_tasks()
        self.win.destroy()


# -----------------------------
# START APP
# -----------------------------
def open_todo_window(user_id):
    ToDoWindow(user_id)


def main():
    root = ctk.CTk()
    app = LoginRegisterWindow(root)
    root.mainloop()


if __name__ == "__main__":
    main()
