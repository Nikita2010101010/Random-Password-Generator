import tkinter as tk
from tkinter import ttk, messagebox
import random
import string
import json
import os

HISTORY_FILE = "history.json"

class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Password Generator")

        # Параметры
        self.length_var = tk.IntVar(value=12)
        self.use_digits = tk.BooleanVar(value=True)
        self.use_letters = tk.BooleanVar(value=True)
        self.use_specials = tk.BooleanVar(value=True)

        # Интерфейс
        self.create_widgets()

        # История
        self.history = []
        self.load_history()

    def create_widgets(self):
        # Длина пароля
        tk.Label(self.root, text="Длина пароля:").pack(anchor='w')
        tk.Scale(self.root, from_=6, to=32, orient='horizontal', variable=self.length_var).pack(fill='x')

        # Чекбоксы
        tk.Checkbutton(self.root, text="Цифры", variable=self.use_digits).pack(anchor='w')
        tk.Checkbutton(self.root, text="Буквы", variable=self.use_letters).pack(anchor='w')
        tk.Checkbutton(self.root, text="Спецсимволы", variable=self.use_specials).pack(anchor='w')

        # Кнопка генерации
        tk.Button(self.root, text="Сгенерировать", command=self.generate_password).pack(pady=10)

        # Таблица истории
        self.tree = ttk.Treeview(self.root, columns=("Password",), show="headings")
        self.tree.heading("Password", text="Сгенерированные пароли")
        self.tree.pack(fill='both', expand=True, pady=10)

    def generate_password(self):
        length = self.length_var.get()
        chars = ""
        if self.use_digits.get():
            chars += string.digits
        if self.use_letters.get():
            chars += string.ascii_letters
        if self.use_specials.get():
            chars += string.punctuation

        if not chars:
            messagebox.showwarning("Ошибка", "Выберите хотя бы один тип символов!")
            return
        if length < 6 or length > 32:
            messagebox.showwarning("Ошибка", "Длина пароля должна быть от 6 до 32 символов.")
            return

        pwd = ''.join(random.choice(chars) for _ in range(length))
        self.tree.insert('', 'end', values=(pwd,))
        self.history.append(pwd)
        self.save_history()

    def load_history(self):
        if os.path.exists(HISTORY_FILE):
            with open(HISTORY_FILE, "r", encoding="utf-8") as f:
                try:
                    self.history = json.load(f)
                except Exception:
                    self.history = []
            for pwd in self.history:
                self.tree.insert('', 'end', values=(pwd,))

    def save_history(self):
        with open(HISTORY_FILE, "w", encoding="utf-8") as f:
            json.dump(self.history, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()
