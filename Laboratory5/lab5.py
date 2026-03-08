from re import *
import csv
def zad1():
    f = open(r'task1-en.txt').read()
    words_with_dot = findall(r'\b[A-Za-z]+\.', f)
    decimal_numbers = findall(r'\b\d*\.\d+\b', f)

    print("Слова с точкой:")
    print(words_with_dot)
    print("\nДробные числа:")
    print(decimal_numbers)
def zad2():
    with open('task2.html', 'r', encoding='utf-8') as file:
        html = file.read()
    reg = r'\b\d*\.?\d+\s*px\b'
    pixel_znach= findall(reg, html)
    print("Все значения в пикселях:")
    print([x for x in pixel_znach])
    print("Количество значений:", len(pixel_znach))
def zad3():
    with open('task3.txt', 'r', encoding='utf-8') as f:
        content = f.read()

    all_ids = findall(r'(?<=\s)\d+(?=\s)', content)
    print(all_ids)
    all_surnames = findall(r'\b[A-Z][a-z]+\b', content)
    all_emails = findall(r'\S+@\S+', content)
    all_dates = findall(r'\d{4}-\d{2}-\d{2}', content)
    all_websites = findall(r'https?://[^\s]+', content)

    print(
        f"{len(all_surnames)} фамилий, {len(all_emails)} email, {len(all_dates)} дат, {len(all_websites)} сайтов")

    with open('result.csv', 'w',newline = '',encoding='utf-8') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['ID', 'Surname', 'Email', 'Date', 'Website'])
        for i in range(min(len(all_ids), len(all_surnames), len(all_emails), len(all_dates), len(all_websites))):
            writer.writerow([
                all_ids[i],
                all_surnames[i],
                all_emails[i],
                all_dates[i],
                all_websites[i]
            ])
zad3()