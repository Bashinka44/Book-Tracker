import tkinter as tk
from tkinter import ttk, messagebox
import json
import os

DATA_FILE = "books.json"

def load_books():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []
    return []

def save_books():
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(books, f, ensure_ascii=False, indent=4)

def update_table(book_list=None):
    for row in table.get_children():
        table.delete(row)
    data = book_list if book_list is not None else books
    for b in data:
        table.insert("", tk.END, values=(b["title"], b["author"], b["genre"], b["pages"]))

def add_book():
    title = entry_title.get().strip()
    author = entry_author.get().strip()
    genre = entry_genre.get().strip()
    pages = entry_pages.get().strip()

    if not title or not author or not genre:
        messagebox.showwarning("Ошибка", "Заполните все поля")
        return

    try:
        pages = int(pages)
        if pages <= 0:
            messagebox.showwarning("Ошибка", "Количество страниц должно быть больше 0")
            return
    except ValueError:
        messagebox.showwarning("Ошибка", "Количество страниц должно быть числом")
        return

    books.append({"title": title, "author": author, "genre": genre, "pages": pages})
    save_books()
    update_table()
    update_genre_list()

    entry_title.delete(0, tk.END)
    entry_author.delete(0, tk.END)
    entry_genre.delete(0, tk.END)
    entry_pages.delete(0, tk.END)

def filter_by_genre():
    genre = combo_genre.get()
    if genre == "Все":
        update_table()
    else:
        filtered = [b for b in books if b["genre"].lower() == genre.lower()]
        update_table(filtered)

def filter_by_pages():
    try:
        min_pages = int(entry_min_pages.get().strip())
        filtered = [b for b in books if b["pages"] >= min_pages]
        update_table(filtered)
    except ValueError:
        messagebox.showwarning("Ошибка", "Введите число страниц")

def reset_filter():
    entry_min_pages.delete(0, tk.END)
    combo_genre.current(0)
    update_table()

def update_genre_list():
    genres = sorted(set(b["genre"] for b in books))
    combo_genre["values"] = ["Все"] + genres
    combo_genre.current(0)

books = load_books()

window = tk.Tk()
window.title("Book Tracker")
window.geometry("750x550")

frame_input = tk.LabelFrame(window, text="Добавить книгу", padx=10, pady=10)
frame_input.pack(fill="x", padx=10, pady=5)

tk.Label(frame_input, text="Название:").grid(row=0, column=0, sticky="e")
entry_title = tk.Entry(frame_input, width=35)
entry_title.grid(row=0, column=1, padx=5, pady=2)

tk.Label(frame_input, text="Автор:").grid(row=1, column=0, sticky="e")
entry_author = tk.Entry(frame_input, width=35)
entry_author.grid(row=1, column=1, padx=5, pady=2)

tk.Label(frame_input, text="Жанр:").grid(row=2, column=0, sticky="e")
entry_genre = tk.Entry(frame_input, width=35)
entry_genre.grid(row=2, column=1, padx=5, pady=2)

tk.Label(frame_input, text="Страниц:").grid(row=3, column=0, sticky="e")
entry_pages = tk.Entry(frame_input, width=10)
entry_pages.grid(row=3, column=1, padx=5, pady=2, sticky="w")

btn_add = tk.Button(frame_input, text="Добавить книгу", command=add_book, bg="#4CAF50", fg="white", width=20)
btn_add.grid(row=4, column=0, columnspan=2, pady=10)

frame_filter = tk.LabelFrame(window, text="Фильтрация", padx=10, pady=10)
frame_filter.pack(fill="x", padx=10, pady=5)

tk.Label(frame_filter, text="Жанр:").grid(row=0, column=0, sticky="e")
combo_genre = ttk.Combobox(frame_filter, width=25)
combo_genre.grid(row=0, column=1, padx=5, pady=2)
btn_filter_genre = tk.Button(frame_filter, text="Применить", command=filter_by_genre)
btn_filter_genre.grid(row=0, column=2, padx=5)
tk.Label(frame_filter, text="Страниц >=").grid(row=1, column=0, sticky="e")
entry_min_pages = tk.Entry(frame_filter, width=10)
entry_min_pages.grid(row=1, column=1, padx=5, pady=2, sticky="w")
btn_filter_pages = tk.Button(frame_filter, text="Применить", command=filter_by_pages)
btn_filter_pages.grid(row=1, column=2, padx=5)

btn_reset = tk.Button(frame_filter, text="Сбросить фильтры", command=reset_filter, bg="#f44336", fg="white")
btn_reset.grid(row=2, column=0, columnspan=3, pady=5)

columns = ("title", "author", "genre", "pages")
table = ttk.Treeview(window, columns=columns, show="headings")
table.heading("title", text="Название")
table.heading("author", text="Автор")
table.heading("genre", text="Жанр")
table.heading("pages", text="Страниц")
table.column("title", width=250)
table.column("author", width=180)
table.column("genre", width=120)
table.column("pages", width=80)
table.pack(fill="both", expand=True, padx=10, pady=10)

update_table()
update_genre_list()

window.mainloop()
