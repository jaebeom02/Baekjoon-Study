# 1475
n = input()
count = [0 for _ in range(10)]

for num in n:
    r_num = int(num)
    count[r_num] += 1

count[6] = (count[6] + count[9] + 1) // 2
count[9] = 0

print(max(count))

# 이 문제 핵심은 빈도수를 생각 할 아이디어와 6와 9를 합해서 경우를 따질 것