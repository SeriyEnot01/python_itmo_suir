import csv

class Item:
    def __init__(self, symbol, size, points):
        self.symbol = symbol
        self.size = size
        self.points = points

def load_items(filename='items.csv'):
    items = []
    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file, delimiter=';')
        for row in reader:
            symbol = row['Обозначение'].strip()
            size = int(row['Размер'].split()[0])
            points = int(row['Очки выживания'].replace('*', ''))
            items.append(Item(symbol, size, points))
    return items


def sborka_backpack():
    items = load_items()
    sorted_items = sorted(items, key=lambda x: (-x.points, x.size))
    backpack = []
    space_used = 0
    total_value = 10

    for item in sorted_items:
        if space_used + item.size <= 9:
            backpack.append(item)
            total_value += item.points
            space_used += item.size

    for item in items:
        if item not in backpack:
            total_value -= item.points

    return backpack, total_value, space_used


def display_backpack(backpack):
    inventory = []
    for item in backpack:
        inventory.extend([item.symbol] * item.size)

    for i in range(0, 9, 3):
        row = inventory[i:i + 3]
        print(", ".join(f"[{item}]" for item in row))

backpack, score, used = sborka_backpack()
display_backpack(backpack)
print(f"Итоговые очки выживания: {score}")