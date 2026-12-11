not_self_number = []
arr = []

for i in range(10001):
    arr.append(i)
    if i < 10:
        i *= 2
        not_self_number.append(i)
    elif i >= 10 and i < 100:
        i = (i // 10) * 11 + (i % 10) * 2
        not_self_number.append(i)
    elif i >= 100 and i < 1000:
        i = (i // 100) * 101 + ((i % 100) // 10) * 11 + (i % 100 % 10) * 2
        not_self_number.append(i)
    else:
        i = (i // 1000) * 1001 + (i % 1000) // 100 * 101 + (i % 1000 % 100) // 10 * 11 + (i % 1000 % 100 % 10) * 2
        not_self_number.append(i)

for i in range(1, 10001):
    if i not in not_self_number:
        print(i)