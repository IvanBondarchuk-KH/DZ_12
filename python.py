from datetime import datetime
import os

# Щоденник

text = input('Що сьогодні сталося? ')

with open('diary.txt', 'a', encoding='utf-8') as file:
    file.write(f"{datetime.now()} - {text}\n")

print('Запис збережено 📓')

# Файл з оцінками

with open("grades.txt", "r", encoding="utf-8") as file:
    grades = [int(x) for x in file.read().split()]

average = sum(grades) / len(grades)
print("Середнє значення:", average)

# Програма з логіном і паролем

login = input("Логін: ")
password = input("Пароль: ")

with open("users.txt", "a", encoding="utf-8") as file:
    file.write(f"{login}:{password}\n")

print("Користувача збережено 🔐")

# Перевірка наявності файлу

filename = "data.txt"

if os.path.exists(filename):
    with open(filename, "r", encoding="utf-8") as file:
        print(file.read())
else:
    print("Файл не знайдено ❌")

# Калькулятор з історією

a = float(input("Число 1: "))
b = float(input("Число 2: "))
result = a + b

with open("calc_history.txt", "a", encoding="utf-8") as file:
    file.write(f"{a} + {b} = {result}\n")

print("Результат:", result)

# Планувальник подій

import json

event = {
    "title": input("Подія: "),
    "date": input("Дата: "),
    "time": input("Час: ")
}

with open("planner.json", "a", encoding="utf-8") as file:
    json.dump(event, file, ensure_ascii=False)
    file.write("\n")

print("Подію збережено 📅")

# Сортування чисел з файлу

with open("numbers.txt", "r", encoding="utf-8") as file:
    numbers = sorted([int(x) for x in file.read().split()])

with open("sorted_numbers.txt", "w", encoding="utf-8") as file:
    file.write(" ".join(map(str, numbers)))

print("Дані відсортовано 🔢")