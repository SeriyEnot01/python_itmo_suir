import tkinter as tk
from tkinter import messagebox
import random
import string
from PIL import Image, ImageTk
import os


def load_background_image():
    try:
        image_path = "subn.jpg"
        if os.path.exists(image_path):
            image_data = Image.open(image_path)
            print(f"Изображение {image_path} успешно загружено")
        else:
            print(f"Файл {image_path} не найден.")
            return None

        image_data = image_data.resize((600, 400), Image.LANCZOS)
        return ImageTk.PhotoImage(image_data)

    except Exception as e:
        print(f"Ошибка загрузки изображения: {e}")
        return None


def generate_random_letters(length):
    return ''.join(random.choice(string.ascii_uppercase) for _ in range(length))


def generate_key():
    number = number_entry.get()
    if len(number) != 6:
        messagebox.showerror("Ошибка", "Введите ровно 6 цифр!")
        return
    try:
        digits_4_5_6 = number[3:6]
        digits_1_2_3 = number[0:3]
        block1 = digits_4_5_6 + generate_random_letters(2)
        block2 = digits_1_2_3 + generate_random_letters(2)
        num1 = int(digits_4_5_6)
        num2 = int(digits_1_2_3)
        sum_result = num1 + num2
        block3 = f"{sum_result:04d}"
        key = f"{block1}-{block2}-{block3}"
        key_var.set(key)

    except Exception as e:
        messagebox.showerror("Ошибка", f"Ошибка генерации ключа: {e}")


def copy_to_clipboard():
    key = key_var.get()
    if key:
        window.clipboard_clear()
        window.clipboard_append(key)
        messagebox.showinfo("Успех", "✅ Ключ скопирован в буфер обмена!")
    else:
        messagebox.showwarning("Предупреждение", "Сначала сгенерируйте ключ!")


def close():
    window.destroy()


window = tk.Tk()
window.title("Subnautica Key Generator")
window.geometry('600x400')
window.resizable(False, False)
background_image = load_background_image()

if background_image:
    # Создаем фон с изображением
    background_label = tk.Label(window, image=background_image)
    background_label.place(x=0, y=0, relwidth=1, relheight=1)
    window_bg = '#1a2238'  # Цвет для полупрозрачных элементов
else:
    # ЕСЛИ ИЗОБРАЖЕНИЕ НЕ ЗАГРУЗИЛОСЬ - БУДЕТ ПРОСТО ЧЕРНЫЙ ФОН
    window.configure(bg='black')
    window_bg = '#1a2238'

# Заголовок
title_label = tk.Label(window,
                       text="SUBNAUTICA KEY GENERATOR",
                       font=('Arial', 18, 'bold'),
                       fg='#ffd700',
                       bg=window_bg)
title_label.pack(pady=20)

# Поле для ввода
input_frame = tk.Frame(window, bg=window_bg)
input_frame.pack(pady=15)

tk.Label(input_frame,
         text="Введите 6-значное число:",
         font=('Arial', 12),
         fg='#ffffff',
         bg=window_bg).pack()

number_entry = tk.Entry(input_frame,
                        font=('Arial', 14),
                        width=15,
                        justify='center',
                        bg='#2a3258',
                        fg='white',
                        insertbackground='white')
number_entry.pack(pady=10)

# Кнопка генерации
generate_btn = tk.Button(window,
                         text="ГЕНЕРИРОВАТЬ КЛЮЧ",
                         font=('Arial', 12, 'bold'),
                         command=generate_key,
                         bg='#d32ce6',
                         fg='white',
                         activebackground='#b82bd4',
                         padx=20,
                         pady=8)
generate_btn.pack(pady=15)

# Поле для отображения ключа
key_frame = tk.Frame(window, bg=window_bg)
key_frame.pack(pady=15)

tk.Label(key_frame,
         text="Сгенерированный ключ:",
         font=('Arial', 11),
         fg='#cccccc',
         bg=window_bg).pack()

key_var = tk.StringVar()
key_display = tk.Entry(key_frame,
                       textvariable=key_var,
                       font=('Courier', 12, 'bold'),
                       width=25,
                       justify='center',
                       state='readonly',
                       readonlybackground='#2a3258',
                       fg='#7bed9f')
key_display.pack(pady=10)

# Фрейм для кнопок
button_frame = tk.Frame(window, bg=window_bg)
button_frame.pack(pady=20)

# Кнопка копирования
copy_btn = tk.Button(button_frame,
                     text="КОПИРОВАТЬ",
                     font=('Arial', 10),
                     command=copy_to_clipboard,
                     bg='#4CAF50',
                     fg='white',
                     activebackground='#45a049',
                     padx=15,
                     pady=5)
copy_btn.pack(side=tk.LEFT, padx=10)

# Кнопка выхода
exit_btn = tk.Button(button_frame,
                     text="ВЫХОД",
                     font=('Arial', 10),
                     command=close,
                     bg='#f44336',
                     fg='white',
                     activebackground='#da190b',
                     padx=15,
                     pady=5)
exit_btn.pack(side=tk.LEFT, padx=10)

window.mainloop()