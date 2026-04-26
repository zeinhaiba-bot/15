print('0-проход, 1-стена, л-ловушка(-10HP), м-монета, ф-выход, з-враг(-50HP), н-вход\n')

s = input("Введите 25 символов: ")

if len(s) != 25:
    print("Ошибка!")
else:
    # Лабиринт
    print("Лабиринт:")
    for i in range(0, 25, 5):
        print(s[i:i+5])

    # Вход и выход
    start = s.find('н')
    end = s.find('ф')

    if start != -1:
        print(f"Вход: строка {start//5}, столбец {start%5}")
    if end != -1:
        print(f"Выход: строка {end//5}, столбец {end%5}")

    # Расстояние
    if start != -1 and end != -1:
        dist = abs(start//5 - end//5) + abs(start%5 - end%5)
        print(f"Расстояние: {dist}")

    # Монеты
    print(f"Монеты: 🟡 * {s.count('м')}")

    # Здоровье
    traps = s.count('л')
    enemies = s.count('з')
    damage = traps * 10 + enemies * 50
    hp_left = max(0, 100 - damage)

    print(f"Ловушек: {traps}, Врагов: {enemies}")
    print(f"Урон: {damage}, Осталось HP: {hp_left}")
    print(f"Итог: {'♥' * (hp_left // 10)}{'♡' * (damage // 10)}")