import csv

def read_items_from_csv(filename='items.csv'):
    items = []
    with open(filename, 'r', encoding='utf-8') as file:
        reader = csv.DictReader(file, delimiter=';')
        for row in reader:
            symbol = row['Обозначение'].strip()
            size_str = row['Размер'].split()[0]
            size = int(size_str)
            points_str = row['Очки выживания']
            points = int(points_str)
            items.append((symbol, size, points))
    return items
# sort_items = sorted(read_items_from_csv(), key = lambda x: (-int(x[2]), int(x[1])))
# print(sort_items)

def sborka_backpack(capacity=9, csv_file='items.csv'):
    all_items = read_items_from_csv(csv_file)
    sorted_items = sorted(all_items, key=lambda x: (-int(x[2]), int(x[1])))
    backpack = []
    total_value = 10
    space_used = 0
    for item in sorted_items:
        if space_used + item[1] <= capacity:
            backpack.append(item)
            total_value += item[2]
            space_used += item[1]
    for item in all_items:
        if item not in backpack:
            total_value -= item[2]

    return backpack, total_value, space_used


def display_backpack(backpack):
    inventory = []
    for item in backpack:
        symbol, size, ochki = item
        inventory.extend([symbol] * size)
    # while len(inventory) < 9:
    #     inventory.append(' ')
    for i in range(0, 9, 3):
        row = inventory[i:i + 3]
        formatted_row = ", ".join(f"[{item}]" for item in row)
        print(formatted_row)

backpack, score, used = sborka_backpack()
display_backpack(backpack)
print(f"Итоговые очки выживания: {score}")

