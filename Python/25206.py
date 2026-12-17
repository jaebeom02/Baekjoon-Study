# 25206
grades = {
    'A+': 4.5, 'A0': 4.0,
    'B+': 3.5, 'B0': 3.0,
    'C+': 2.5, 'C0': 2.0,
    'D+': 1.5, 'D0': 1.0,
    'F': 0.0
}

all_sum = 0
total_credits = 0

for _ in range(20):
    obj, score, grade = input().split()
    score = float(score)

    if grade == 'P':
        continue

    all_sum += score * grades[grade]
    total_credits += score

ans = all_sum / total_credits
print(ans)

# 딕셔너리 이용해서 간단히