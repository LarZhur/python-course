# read_db.py — читаємо базу habits.db з Python через pandas.
# Запуск:  python read_db.py   (habits.db має лежати поруч; якщо немає — python make_db.py)
# Потрібно лише pandas: sqlite3 вже вбудований у Python.

import sqlite3
from pathlib import Path

import pandas as pd

DB_FILE = Path(__file__).resolve().parent / "habits.db"

# 1. Підключаємося до бази (це просто файл)
conn = sqlite3.connect(DB_FILE)

# 2. Уся таблиця → DataFrame
habits = pd.read_sql_query("SELECT * FROM habits", conn)
print(habits)
print()

# 3. Складний запит з JOIN і GROUP BY → теж DataFrame
query = """
SELECT p.name AS person,
       SUM(h.price_uah * ph.times_per_week * 52) AS per_year
FROM person_habits AS ph
JOIN people AS p ON p.id = ph.person_id
JOIN habits AS h ON h.id = ph.habit_id
GROUP BY p.name
ORDER BY per_year DESC
"""
totals = pd.read_sql_query(query, conn)
print(totals)
print()

# 4. Запит із параметром: значення передаємо окремо, через ?
#    Ніколи не вклеюйте введення людини в SQL через f-рядок.
city = "Київ"
people = pd.read_sql_query(
    "SELECT name, city FROM people WHERE city = ?", conn, params=(city,)
)
print(people)

# 5. Закриваємо з'єднання
conn.close()
