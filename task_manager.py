import tkinter as tk
from tkinter import messagebox

# إنشاء نافذة رئيسية
root = tk.Tk()
root.title("Task Manager")
root.geometry("400x400")

tasks = []

# دوال التحكم
def add_task():
    task = task_entry.get()
    if task != "":
        tasks.append(task)
        update_listbox()
        task_entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task!")

def delete_task():
    try:
        selected_index = listbox.curselection()[0]
        tasks.pop(selected_index)
        update_listbox()
    except IndexError:
        messagebox.showwarning("Warning", "Please select a task to delete!")

def update_listbox():
    listbox.delete(0, tk.END)
    for task in tasks:
        listbox.insert(tk.END, task)

# واجهة المستخدم
task_entry = tk.Entry(root, width=30)
task_entry.pack(pady=10)

add_button = tk.Button(root, text="Add Task", width=10, command=add_task)
add_button.pack(pady=5)

delete_button = tk.Button(root, text="Delete Task", width=10, command=delete_task)
delete_button.pack(pady=5)

listbox = tk.Listbox(root, width=50)
listbox.pack(pady=20)

root.mainloop()