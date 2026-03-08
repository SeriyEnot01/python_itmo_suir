def flag():
    RED = '\u001b[41m'
    WHITE = '\u001b[47m'
    END = '\u001b[0m'
    pattern = [
        "RRRRR",
        "RRWRR",
        "RWWWR",
        "RRWRR",
        "RRRRR"
    ]

    for row in pattern:
        for char in row:
            if char == 'R':
                print(f"{RED}  {END}", end="")
            else:
                print(f"{WHITE}  {END}", end="")
        print()
def usor():
    RED = '\u001b[41m'
    WHITE = '\u001b[47m'
    END = '\u001b[0m'
    pattern = [
        " WWWW  WWWW ",
        "WW  WWWW  WW",
        "W    WW    W",
        "W    WW    W",
        "WW  WWWW  WW",
        " WWWW  WWWW "
    ]

    for row in pattern:
        for char in row:
            if char == 'W':
                print(f"{WHITE} {END}", end="")
            else:
                print(" ", end="")
        print()
def func():
    RED = '\u001b[41m'
    GREEN = '\u001b[42m'
    BLUE = '\u001b[44m'
    END = '\u001b[0m'
    def func(x): # Функция y = x / 3
        return x / 3
    size = 8 # Создаем график 9x9
    graph = [[' ' for _ in range(size)] for _ in range(size)]

    for x in range(size):  # Заполняем точки функции
        y = func(x)
        y_pos = size - 1 - int(y)
        if 0 <= y_pos < size:
            graph[y_pos][x] = '█'
    print("y = x/3")
    for i in range(size): # Рисуем
        print(f"{BLUE}|{END}", end="")
        for j in range(size):
            if graph[i][j] == '█':
                print(f"{RED}█{END}", end="")
            else:
                print(" ", end="")
        print()
    print(f"{GREEN}—{END}" * (size + 1) + f"{GREEN}> x{END}")
def diagramma():
    f = [abs(float(x)) for x in open('sequence.txt')]
    main, ost = 0,0
    for x in f:
        if x <= 3:
            main += 1
        else:
            ost += 1
    mainproc = round((main/len(f)) * 100)
    ostproc = round((ost / len(f)) * 100)
    print(f'Числа от -3 до 3:{mainproc}%', '\x1b[48;5;27;10m ' * mainproc, '\x1b[0m')
    print(f'Остальные       :{ostproc}%', '\x1b[48;5;27;10m ' * ostproc, '\x1b[0m')
flag()
usor()
func()
diagramma()