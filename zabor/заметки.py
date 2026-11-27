import tkinter as tk
from tkinter import messagebox
import json
import os

NOTES_FILE = "notes.json"

def load_notes():
    if os.path.exists(NOTES_FILE):
        try:
            with open(NOTES_FILE, "r", encoding="utf-8") as f:
                notes = json.load(f)
                for note in notes:
                    notes_list.insert(tk.END, note)
        except:
            pass

def save_notes_to_file():
    notes = notes_list.get(0, tk.END)
    with open(NOTES_FILE, "w", encoding="utf-8") as f:
        json.dump(list(notes), f, ensure_ascii=False, indent=2)

def save_note():
    note = entry.get()
    if not note:
        messagebox.showwarning("Внимание", "Поле пустое!")
        return
    notes_list.insert(tk.END, note)
    entry.delete(0, tk.END)
    save_notes_to_file()

def delete_note():
    selected = notes_list.curselection()
    if selected:
        notes_list.delete(selected[0])
        save_notes_to_file()
    else:
        messagebox.showinfo("Инфо", "Выберите заметку для удаления")

root = tk.Tk()
root.title("Мои заметки")
root.geometry("300x400")

entry = tk.Entry(root, width=40)
entry.pack(pady=10)

btn_save = tk.Button(root, text="Добавить заметку", command=save_note)
btn_save.pack(pady=5)

notes_list = tk.Listbox(root, width=40, height=15)
notes_list.pack(pady=10)

btn_delete = tk.Button(root, text="Удалить выбранную", command=delete_note)
btn_delete.pack(pady=5)

load_notes()

root.mainloop()
