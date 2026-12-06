-- Заняття 7. Усі запити із заняття по кроках.
-- Відкрийте habits.db у DB Browser for SQLite → вкладка «Execute SQL».
-- Виділіть один запит і натисніть Ctrl+Enter (або Ctrl+E), щоб виконати лише його.

-- ===== Крок 3. SELECT: дістаємо дані =====

-- 3.1 усі рядки й усі стовпці
SELECT * FROM habits;

-- 3.2 лише потрібні стовпці
SELECT name, price_uah FROM habits;

-- 3.3 WHERE: умова для рядків
SELECT name, price_uah FROM habits
WHERE price_uah >= 150;

SELECT name, price_uah, category FROM habits
WHERE category = 'їжа' AND price_uah < 200;

SELECT name FROM habits
WHERE name LIKE '%кав%';

-- 3.4 ORDER BY і LIMIT: сортуємо і беремо перші
SELECT name, price_uah FROM habits
ORDER BY price_uah DESC
LIMIT 3;

-- 3.5 обчислений стовпець і псевдонім AS (як cost_per_year у calculator.py)
SELECT name, price_uah * 7 * 52 AS year_if_daily
FROM habits
ORDER BY year_if_daily DESC;


-- ===== Крок 4. JOIN: з'єднуємо таблиці =====

-- 4.3 INNER JOIN: лише ті, у кого є пара
SELECT p.name, ph.habit_id, ph.times_per_week
FROM people AS p
JOIN person_habits AS ph ON ph.person_id = p.id;

-- 4.4 LEFT JOIN: усі люди, навіть без звичок (там буде NULL)
SELECT p.name, ph.habit_id
FROM people AS p
LEFT JOIN person_habits AS ph ON ph.person_id = p.id;

-- 4.4 хто ще не додав жодної звички
SELECT p.name
FROM people AS p
LEFT JOIN person_habits AS ph ON ph.person_id = p.id
WHERE ph.person_id IS NULL;

-- 4.5 звички, яких ніхто не обрав
SELECT h.name
FROM habits AS h
LEFT JOIN person_habits AS ph ON ph.habit_id = h.id
WHERE ph.habit_id IS NULL;


-- ===== Крок 5. Складний SELECT: три таблиці =====

-- 5.1 хто, що і скільки витрачає за рік
SELECT p.name AS person,
       h.name AS habit,
       h.price_uah * ph.times_per_week * 52 AS per_year
FROM person_habits AS ph
JOIN people AS p ON p.id = ph.person_id
JOIN habits AS h ON h.id = ph.habit_id
ORDER BY per_year DESC;

-- 5.2 те саме, але лише Київ і лише їжа
SELECT p.name AS person, h.name AS habit,
       h.price_uah * ph.times_per_week * 52 AS per_year
FROM person_habits AS ph
JOIN people AS p ON p.id = ph.person_id
JOIN habits AS h ON h.id = ph.habit_id
WHERE p.city = 'Київ' AND h.category = 'їжа'
ORDER BY per_year DESC;


-- ===== Крок 6. Агрегати, GROUP BY, HAVING =====

-- 6.1 агрегати на всю таблицю
SELECT COUNT(*)       AS habits_count,
       MIN(price_uah) AS cheapest,
       MAX(price_uah) AS most_expensive,
       ROUND(AVG(price_uah), 1) AS avg_price,
       SUM(price_uah) AS total
FROM habits;

-- 6.2 GROUP BY: скільки витрачає кожна людина за рік
SELECT p.name AS person,
       COUNT(*) AS habits,
       SUM(h.price_uah * ph.times_per_week * 52) AS per_year
FROM person_habits AS ph
JOIN people AS p ON p.id = ph.person_id
JOIN habits AS h ON h.id = ph.habit_id
GROUP BY p.name
ORDER BY per_year DESC;

-- 6.3 GROUP BY за категорією
SELECT h.category,
       SUM(h.price_uah * ph.times_per_week * 52) AS per_year
FROM person_habits AS ph
JOIN habits AS h ON h.id = ph.habit_id
GROUP BY h.category
ORDER BY per_year DESC;

-- 6.4 HAVING: лише ті, хто витрачає понад 50 000 грн за рік
SELECT p.name AS person,
       SUM(h.price_uah * ph.times_per_week * 52) AS per_year
FROM person_habits AS ph
JOIN people AS p ON p.id = ph.person_id
JOIN habits AS h ON h.id = ph.habit_id
GROUP BY p.name
HAVING per_year > 50000
ORDER BY per_year DESC;

-- 6.5 WHERE і HAVING разом: лише їжа, і лише ті, в кого понад 30 000
SELECT p.name AS person,
       SUM(h.price_uah * ph.times_per_week * 52) AS food_per_year
FROM person_habits AS ph
JOIN people AS p ON p.id = ph.person_id
JOIN habits AS h ON h.id = ph.habit_id
WHERE h.category = 'їжа'
GROUP BY p.name
HAVING food_per_year > 30000
ORDER BY food_per_year DESC;
