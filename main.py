ex = {}

a = int(input("сколько игроков вы введете?"))
for i in range(a):
    na = input("Введите имена игроков, затем по очереди их результаты 0 - 100")
    o1 = int(input())
    o2 = int(input())
    o3 = int(input())
    ex[na] = (o1, o2, o3)

def  calculate_total(scores):
    return scores[0] + scores[1] + scores[2]
t = {}
for name, scores in ex.items():
    t[name] = calculate_total(scores)

s = sorted(t.items(), key=lambda item: item[1], reverse=True)

print("Игроки:")
for name, total in s:
    print(f"{name}: {ex[name]}, Сумма: {total}")

if len(t) > 0:
    suma = sum(t.values())
    ab = suma / len(t)
    maxs = max(t.values())

    lid = []
    for name, total in t.items():
        if total == maxs:
            lid.append(name)

print(f"Среднее {ab}")
print(f"Среднее {maxs}")
print(f"ПобедителиЖ {lid}")


