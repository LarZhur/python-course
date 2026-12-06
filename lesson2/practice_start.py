# Практика заняття 2 (слайд 15). Дані навчальні, вигадані.
requests = [
    {"id": 1, "service": "юрист", "wait_days": 5, "resolved": True},
    {"id": 2, "service": "житло", "wait_days": 12, "resolved": False},
    {"id": 3, "service": "робота", "wait_days": 2, "resolved": True},
    {"id": 4, "service": "юрист", "wait_days": 9, "resolved": True},
    {"id": 5, "service": "медицина", "wait_days": 1, "resolved": True},
    {"id": 6, "service": "житло", "wait_days": 15, "resolved": False},
]

# Завдання 1. Змініть межу "швидко" з 3 на 1. Передбачте мітки ДО запуску, потім запустіть.
for r in requests:
    if r["wait_days"] <= 3:
        label = "швидко"
    elif r["wait_days"] <= 10:
        label = "нормально"
    else:
        label = "довго"
    print(r["id"], r["service"], label)

# Завдання 2. Додайте четвертий показник: найбільший час очікування (очікуємо 15).
# Підказка: почніть з max_wait = 0, у циклі порівнюйте r["wait_days"] з max_wait.

# Завдання 3. Додайте сьоме звернення зі своїми вигаданими даними (requests.append(...)).
# Порахуйте нове середнє вручну і порівняйте з кодом.
