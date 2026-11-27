import tkinter as tk
from tkinter import messagebox
import random

def generate_number():
    try:
        min_val = int(entry_min.get() or 1)
        max_val = int(entry_max.get() or 100)
        if min_val > max_val:
            messagebox.showerror("Ошибка", "Минимум не может быть больше максимума!")
            return
        result = random.randint(min_val, max_val)
        result_label.config(text=str(result))
        history_list.insert(tk.END, result)
        if history_list.size() > 10:
            history_list.delete(0)
    except ValueError:
        messagebox.showerror("Ошибка", "Введи корректные числа!")

root = tk.Tk()
root.title("Рандомайзер чисел")
root.geometry("300x350")

tk.Label(root, text="РАНДОМАЙЗЕР ЧИСЕЛ", font=("Arial", 12, "bold")).pack(pady=10)

# Ввод диапазона
frame = tk.Frame(root)
frame.pack(pady=10)
tk.Label(frame, text="От:").pack(side=tk.LEFT, padx=5)
entry_min = tk.Entry(frame, width=10)
entry_min.insert(0, "1")
entry_min.pack(side=tk.LEFT, padx=2)
tk.Label(frame, text="До:").pack(side=tk.LEFT, padx=5)
entry_max = tk.Entry(frame, width=10)
entry_max.insert(0, "100")
entry_max.pack(side=tk.LEFT, padx=2)

# Кнопка
tk.Button(root, text="Генерировать", command=generate_number, bg="#90EE90", font=("Arial", 10)).pack(pady=10)

# Результат
result_label = tk.Label(root, text="?", font=("Arial", 32, "bold"), fg="blue")
result_label.pack(pady=20)

# История
tk.Label(root, text="История:", font=("Arial", 10, "bold")).pack()
history_list = tk.Listbox(root, height=8, width=35)
history_list.pack(pady=5)

root.mainloop()