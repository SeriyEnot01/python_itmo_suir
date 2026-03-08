from csv import*
from datetime import datetime
import random
import xml.dom.minidom as minidom

def first():
    count = 0
    with open('books.csv', 'r') as csvfile:
        table = reader(csvfile, delimiter=';')
        for row in table:
            if len(row[1]) > 30:
                # print(row[1])
                count += 1
    print(count)

def search_books(author_name, max_results=None):
    found_books = []
    with open('books.csv', 'r', encoding='cp1251') as file:
        table = reader(file,delimiter=';')
        for row in table:
            author = row[3]
            datestr = row[6]
            try:
                date_obj = datetime.strptime(datestr, '%d.%m.%Y %H:%M')
            except ValueError:
                continue
            if (author_name.lower() in author.lower() and date_obj.year >= 2018):
                found_books.append(row)
                if max_results and len(found_books) >= max_results:
                    break
    return found_books
def second(name):
    authors = name
    result = search_books(authors)
    print(f"Книги автора '{authors}' (от 2018 года):")
    for book in result:
        print(f"Название: {book[1]}, Автор: {book[3]}, Дата: {book[6]}")

def third():
    with open('books.csv', 'r', encoding='cp1251') as file:
        table = list(reader(file, delimiter=';'))
    books = random.sample(table[1:] if len(table) > 1 else table, min(20, len(table) - 1))
    with open('references.txt', 'w', encoding='utf-8') as output:
        for i, book in enumerate(books, 1):
            author = book[3] if len(book) > 3 else "Автор не указан"
            title = book[1] if book[0] else "Название не указано"
            year = book[6] if len(book) > 2 else "год не указан"
            reference = f"{author}. {title} - {year}"
            output.write(f"{i}. {reference}\n")

def chetyre():
    xml_file= open('currency.xml', 'r')
    xml_data= xml_file.read()
    dom = minidom.parseString(xml_data)
    dom.normalize()
    valutes = dom.getElementsByTagName('Valute')
    books_dict = {}
    for valut in valutes:
        name_elements = valut.getElementsByTagName('Name')
        charcod_elements = valut.getElementsByTagName('CharCode')
        if  name_elements and charcod_elements:
            name = name_elements[0].firstChild.data.strip()
            charcode = charcod_elements[0].firstChild.data.strip().upper()
            books_dict[name] = charcode

    xml_file.close()
    print("Словарь 'Name - CharCode':")
    for name, code in books_dict.items():
        print(f"{name} - {code}")

    print(f"\nВсего записей: {len(books_dict)}")
#
# first()
# second('Людмила Петрановская')
third()
# chetyre()