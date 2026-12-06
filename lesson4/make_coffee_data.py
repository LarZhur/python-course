"""Заняття 4. Створює навчальні дані (вигадані продажі кави двох точок за 8 тижнів).
Запуск:  python make_coffee_data.py
Результат: файли coffee_sales.csv (336 рядків) і coffee_prices.csv (3 рядки) у поточній папці.
Це навчальні дані, створені кодом, а не реальні продажі.
"""
import pandas as pd
import numpy as np

dates = pd.date_range("2026-09-01", periods=56, freq="D")
rows = []
for i, d in enumerate(dates):
    for shop in ["Центр", "Лівий берег"]:
        for drink in ["Еспресо", "Капучино", "Лате"]:
            base = {"Еспресо": 30, "Капучино": 22, "Лате": 18}[drink]
            bonus = 8 if shop == "Центр" else 0
            weekend = 6 if d.dayofweek >= 5 else 0
            cups = base + bonus + weekend + (i // 7) + (i * 7 + len(drink)) % 5 + (i * 5 + len(shop) * 3) % 4
            rows.append([d, shop, drink, cups])
sales = pd.DataFrame(rows, columns=["date", "shop", "drink", "cups"])
prices = pd.DataFrame({"drink": ["Еспресо", "Капучино", "Лате"], "price": [60, 85, 95]})


sales.to_csv("coffee_sales.csv", index=False)
prices.to_csv("coffee_prices.csv", index=False)
print(sales.shape, prices.shape)
print(sales.head(3))
