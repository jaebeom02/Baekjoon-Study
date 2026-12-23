# 2167
n, m = map(int, input().split())
arr = [[0] * (m + 1)]

for _ in range(n):
    arr.append([0] + list(map(int, input().split())))

prefix = [[0] * (m + 1) for _ in range(n + 1)]

for i in range(1, n + 1):
    for j in range(1, m + 1):
        prefix[i][j] = arr[i][j] + prefix[i - 1][j] + prefix[i][j - 1] - prefix[i - 1][j - 1]

k = int(input())

for _ in range(k):
    i, j, x, y = map(int, input().split())

    total = prefix[x][y] - prefix[i - 1][y] - prefix[x][j - 1] + prefix[i - 1][j - 1]
    print(total)

# 그냥 풀면 쉬웠으나, 시간 초과가 발생함.
# 누적합제거를 이용한 아이디어를 생각해서 풀어야 해서 처음 접하니 어려웠음..