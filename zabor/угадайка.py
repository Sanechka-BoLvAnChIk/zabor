import tkinter as tk
from tkinter import messagebox
import random

def start_game():
    try:
        limit = int(entry_limit.get())
        if limit <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Ошибка", "Введи положительное целое число для диапазона!")
        return

    global secret_number, attempts
    secret_number = random.randint(-limit, limit)
    attempts = 0
    result_label.config(text=f"Я загадал число от {-limit} до {limit}. Угадай!")
    entry_guess.delete(0, tk.END)
    entry_guess.focus()

def check_guess():
    global attempts
    try:
        guess = int(entry_guess.get())
    except ValueError:
        messagebox.showwarning("Внимание", "Вводи только целые числа!")
        entry_guess.delete(0, tk.END)
        return

    attempts += 1

    if guess == secret_number:
        result_label.config(text=f"🎉 Ура! Ты угадал число {secret_number} за {attempts} попыток!")
        messagebox.showinfo("Победа", f"Ты угадал число {secret_number} за {attempts} попыток!")
    elif guess < secret_number:
        result_label.config(text="📈 Моё число больше. Попробуй ещё.")
    else:
        result_label.config(text="📉 Моё число меньше. Попробуй ещё.")

    entry_guess.delete(0, tk.END)

root = tk.Tk()
root.title("Угадай число")
root.geometry("400x300")

tk.Label(root, text="Введи предел диапазона (например, 50 → от -50 до 50):").pack(pady=5)
entry_limit = tk.Entry(root, width=20)
entry_limit.pack(pady=5)

btn_start = tk.Button(root, text="Начать игру", command=start_game)
btn_start.pack(pady=10)

tk.Label(root, text="Твоя догадка:").pack(pady=5)
entry_guess = tk.Entry(root, width=20)
entry_guess.pack(pady=5)

btn_check = tk.Button(root, text="Проверить", command=check_guess)
btn_check.pack(pady=5)

result_label = tk.Label(root, text="", wraplength=350, justify="center")
result_label.pack(pady=15)

root.mainloop()