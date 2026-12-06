# Навчальний приклад: псевдокод із заняття, переписаний у Python
prices = [250, 480, 199, 300]
total = 0
for price in prices:
    total = total + price
if total >= 1000:
    print("Безкоштовна доставка")
else:
    print("Не вистачає до 1000:", 1000 - total)
