# make_db.py — створює навчальну базу habits.db для заняття 7.
# Таблиці створюємо SQL-запитами CREATE TABLE (це матеріал «Для поглиблення»).
# Усі дані вигадані.
# Запуск:  python make_db.py   → поруч з'явиться habits.db

import sqlite3
from pathlib import Path

DB_FILE = Path(__file__).resolve().parent / "habits.db"

SCHEMA = """
DROP TABLE IF EXISTS person_habits;
DROP TABLE IF EXISTS people;
DROP TABLE IF EXISTS habits;
DROP TABLE IF EXISTS dreams;

-- Хто рахує свої звички
CREATE TABLE people (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    name  TEXT NOT NULL,
    city  TEXT
);

-- Звички та їхня ціна (як habits.csv, плюс категорія)
CREATE TABLE habits (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    name      TEXT NOT NULL UNIQUE,
    price_uah INTEGER NOT NULL CHECK (price_uah > 0),
    category  TEXT
);

-- Хто яку звичку має і скільки разів на тиждень
CREATE TABLE person_habits (
    person_id      INTEGER NOT NULL REFERENCES people(id),
    habit_id       INTEGER NOT NULL REFERENCES habits(id),
    times_per_week INTEGER NOT NULL DEFAULT 1,
    PRIMARY KEY (person_id, habit_id)
);

-- Мрії (як dreams.csv)
CREATE TABLE dreams (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    name      TEXT NOT NULL,
    price_uah INTEGER NOT NULL
);
"""

PEOPLE = [
    ("Оксана", "Київ"),
    ("Ірина", "Львів"),
    ("Марія", "Одеса"),
    ("Наталія", "Київ"),
    ("Олена", "Дніпро"),
    ("Тетяна", "Львів"),      # звичок ще не додала → видно в LEFT JOIN
]

HABITS = [
    ("кава з собою", 80, "їжа"),
    ("таксі", 200, "транспорт"),
    ("доставка їжі", 450, "їжа"),
    ("перекус у кафе", 150, "їжа"),
    ("солодощі", 60, "їжа"),
    ("кінотеатр", 250, "розваги"),   # її ніхто не обрав → видно в LEFT JOIN
]

# (person_id, habit_id, times_per_week)
PERSON_HABITS = [
    (1, 1, 7), (1, 2, 2),
    (2, 1, 5), (2, 3, 2), (2, 5, 3),
    (3, 2, 4), (3, 4, 3),
    (4, 3, 3), (4, 1, 3),
    (5, 5, 7),
]

DREAMS = [
    ("квитки на потяг до моря для двох", 3000),
    ("велосипед дитині", 7000),
    ("курс англійської на рік", 12000),
    ("вихідні в Карпатах для сім'ї", 15000),
    ("новий ноутбук", 35000),
    ("відпустка за кордоном", 60000),
]


def main():
    with sqlite3.connect(DB_FILE) as conn:
        conn.executescript(SCHEMA)
        conn.executemany("INSERT INTO people (name, city) VALUES (?, ?)", PEOPLE)
        conn.executemany(
            "INSERT INTO habits (name, price_uah, category) VALUES (?, ?, ?)", HABITS
        )
        conn.executemany(
            "INSERT INTO person_habits (person_id, habit_id, times_per_week) VALUES (?, ?, ?)",
            PERSON_HABITS,
        )
        conn.executemany("INSERT INTO dreams (name, price_uah) VALUES (?, ?)", DREAMS)
    conn.close()
    print("Готово:", DB_FILE.name)
    for table in ("people", "habits", "person_habits", "dreams"):
        with sqlite3.connect(DB_FILE) as conn:
            n = conn.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        conn.close()
        print(f"  {table}: {n} рядків")


if __name__ == "__main__":
    main()
