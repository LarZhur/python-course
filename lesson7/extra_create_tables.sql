-- Заняття 7. Для поглиблення: створюємо таблиці і дані SQL-запитами.
-- Спробуйте в новій порожній базі (New Database → Cancel у вікні таблиці → Execute SQL).
-- Виконайте все разом (F5 або Ctrl+Return без виділення), потім Write Changes.

-- Д.1 таблиця з правилами
CREATE TABLE people (
    id    INTEGER PRIMARY KEY AUTOINCREMENT,
    name  TEXT NOT NULL,
    city  TEXT
);

CREATE TABLE habits (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    name      TEXT NOT NULL UNIQUE,
    price_uah INTEGER NOT NULL CHECK (price_uah > 0),
    category  TEXT
);

-- Д.2 таблиця-зв'язка із зовнішніми ключами
CREATE TABLE person_habits (
    person_id      INTEGER NOT NULL REFERENCES people(id),
    habit_id       INTEGER NOT NULL REFERENCES habits(id),
    times_per_week INTEGER NOT NULL DEFAULT 1,
    PRIMARY KEY (person_id, habit_id)
);

-- Д.3 додаємо дані
INSERT INTO people (name, city) VALUES ('Оксана', 'Київ'), ('Ірина', 'Львів');
INSERT INTO habits (name, price_uah, category)
VALUES ('кава з собою', 80, 'їжа'),
       ('таксі', 200, 'транспорт'),
       ('спортзал', 300, 'здоров''я');      -- апостроф подвоюємо
INSERT INTO person_habits (person_id, habit_id, times_per_week)
VALUES (1, 1, 7), (1, 2, 2), (2, 1, 5);

-- змінюємо і видаляємо (завжди з WHERE!)
UPDATE habits SET price_uah = 90 WHERE name = 'кава з собою';
DELETE FROM habits WHERE name = 'спортзал';

-- Д.4 змінюємо структуру
ALTER TABLE habits ADD COLUMN note TEXT;
-- DROP TABLE IF EXISTS habits;   -- видаляє таблицю з даними, обережно

-- перевірка
SELECT p.name, h.name, ph.times_per_week
FROM person_habits AS ph
JOIN people AS p ON p.id = ph.person_id
JOIN habits AS h ON h.id = ph.habit_id;


-- Д.7 Бонус (у базі habits.db): на які мрії вистачило б грошей Олені
-- WITH totals AS (
--     SELECT p.name AS person,
--            SUM(h.price_uah * ph.times_per_week * 52) AS per_year
--     FROM person_habits AS ph
--     JOIN people AS p ON p.id = ph.person_id
--     JOIN habits AS h ON h.id = ph.habit_id
--     GROUP BY p.name
-- )
-- SELECT d.name AS dream
-- FROM totals AS t
-- JOIN dreams AS d ON d.price_uah <= t.per_year
-- WHERE t.person = 'Олена'
-- ORDER BY d.price_uah;
