"""Заняття 4. «Погана» діаграма для вправи: знайдіть недоліки (їх щонайменше п’ять).
Запуск:  python bad_chart.py   (потрібен файл coffee_sales.csv з make_coffee_data.py)
Результат: before.png
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

sales = pd.read_csv("coffee_sales.csv", parse_dates=["date"])
prices = pd.read_csv("coffee_prices.csv")
full = sales.merge(prices, on="drink", how="left")
full["revenue"] = full["cups"] * full["price"]
by_day = full.groupby(full["date"].dt.day_name())["revenue"].sum()
fig, ax = plt.subplots(figsize=(5, 4))
ax.bar(range(7), by_day.values, color=["red", "green", "blue", "orange", "purple", "cyan", "yellow"])
ax.set_ylim(by_day.min() * 0.97, by_day.max() * 1.01)
plt.savefig("before.png", dpi=120)
print("saved before.png")
