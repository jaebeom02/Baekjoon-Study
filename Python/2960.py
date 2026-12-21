# 2960
n, k = map(int, input().split())
count = 0
deleted = [False] * (n + 1)

for i in range(2, n + 1):
    if deleted[i] == True:
        continue

    for j in range(i, n + 1, i):
        if deleted[j] == True:
            continue

        deleted[j] = True
        count += 1

        if count == k:
            print(j)
            exit()

# 중복 제거 True/False로 구현할 것!
# 처음엔 1000이하 소수를 리스트에 다 넣고 차례대로 배수를 뺄라 했지만
# 그럴 필요 없이 n 범위 내에서 가장 작은 수 부터 배수를 제거하고
# 중복을 제거해서 계속 세는 방식이 더 탁월하다