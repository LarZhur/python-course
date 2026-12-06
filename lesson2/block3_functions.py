# Блок 3: функції
requests = [
    {"id": 1, "service": "юрист", "wait_days": 5, "resolved": True},
    {"id": 2, "service": "житло", "wait_days": 12, "resolved": False},
    {"id": 3, "service": "робота", "wait_days": 2, "resolved": True},
    {"id": 4, "service": "юрист", "wait_days": 9, "resolved": True},
    {"id": 5, "service": "медицина", "wait_days": 1, "resolved": True},
    {"id": 6, "service": "житло", "wait_days": 15, "resolved": False},
]

def average_wait(records):
    total = 0
    for r in records:
        total = total + r["wait_days"]
    return total / len(records)

def share_resolved(records):
    count = 0
    for r in records:
        if r["resolved"]:
            count = count + 1
    return count / len(records) * 100

def classify_wait(days):
    if days <= 3:
        return "швидко"
    elif days <= 10:
        return "нормально"
    else:
        return "довго"

print(round(average_wait(requests), 1))
print(round(share_resolved(requests), 1))
print(classify_wait(12))

assert classify_wait(3) == "швидко"
assert classify_wait(10) == "нормально"
assert round(average_wait(requests), 1) == 7.3
print("Усі перевірки пройдено")
