# Блок 2: навчальний набір "звернення до центру допомоги"
requests = [
    {"id": 1, "service": "юрист", "wait_days": 5, "resolved": True},
    {"id": 2, "service": "житло", "wait_days": 12, "resolved": False},
    {"id": 3, "service": "робота", "wait_days": 2, "resolved": True},
    {"id": 4, "service": "юрист", "wait_days": 9, "resolved": True},
    {"id": 5, "service": "медицина", "wait_days": 1, "resolved": True},
    {"id": 6, "service": "житло", "wait_days": 15, "resolved": False},
]
print(len(requests))
print(requests[0]["service"])

# три показники циклом
total = len(requests)
resolved_count = 0
wait_sum = 0
for r in requests:
    wait_sum = wait_sum + r["wait_days"]
    if r["resolved"]:
        resolved_count = resolved_count + 1
print("Звернень:", total)
print("Вирішено, %:", round(resolved_count / total * 100, 1))
print("Середнє очікування, днів:", round(wait_sum / total, 1))

# підрахунок за послугами словником
by_service = {}
for r in requests:
    s = r["service"]
    by_service[s] = by_service.get(s, 0) + 1
print(by_service)

# класифікація
for r in requests:
    if r["wait_days"] <= 3:
        label = "швидко"
    elif r["wait_days"] <= 10:
        label = "нормально"
    else:
        label = "довго"
    print(r["id"], r["service"], label)
