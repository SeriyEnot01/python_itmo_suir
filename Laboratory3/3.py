import tkinter as tk
from tkinter import messagebox
import random
import string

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
window.title("Dota 2 Key Generator")
window.geometry('600x400')
window.configure(bg='#0a1428')

# Заголовок
title_label = tk.Label(window,
                       text="DOTA 2 KEY GENERATOR",
                       font=('Arial', 18, 'bold'),
                       fg='#ffd700',
                       bg='#0a1428')
title_label.pack(pady=20)

# Поле для ввода
input_frame = tk.Frame(window, bg='#0a1428')
input_frame.pack(pady=15)

tk.Label(input_frame,
         text="Введите 6-значное число:",
         font=('Arial', 12),
         fg='#ffffff',
         bg='#0a1428').pack()

number_entry = tk.Entry(input_frame,
                        font=('Arial', 14),
                        width=15,
                        justify='center')
number_entry.pack(pady=10)

# Кнопка генерации
generate_btn = tk.Button(window,
                         text="ГЕНЕРИРОВАТЬ КЛЮЧ",
                         font=('Arial', 12, 'bold'),
                         command=generate_key,
                         bg='#d32ce6',
                         fg='white',
                         padx=20,
                         pady=8)
generate_btn.pack(pady=15)

# Поле для отображения ключа
key_frame = tk.Frame(window, bg='#0a1428')
key_frame.pack(pady=15)

tk.Label(key_frame,
         text="Сгенерированный ключ:",
         font=('Arial', 11),
         fg='#cccccc',
         bg='#0a1428').pack()

key_var = tk.StringVar()
key_display = tk.Entry(key_frame,
                       textvariable=key_var,
                       font=('Courier', 12, 'bold'),
                       width=25,
                       justify='center',
                       state='readonly')
key_display.pack(pady=10)

# Фрейм для кнопок
button_frame = tk.Frame(window, bg='#0a1428')
button_frame.pack(pady=20)

# Кнопка копирования
copy_btn = tk.Button(button_frame,
                     text="КОПИРОВАТЬ",
                     font=('Arial', 10),
                     command=copy_to_clipboard,
                     bg='#4CAF50',
                     fg='white',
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
                     padx=15,
                     pady=5)
exit_btn.pack(side=tk.LEFT, padx=10)

window.mainloop()