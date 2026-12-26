# 2740(실5)
n, m = map(int, input().split())
a = []
b = []

for _ in range(n):
    a.append(list(map(int, input().split())))

m, k = map(int, input().split())

for _ in range(m):
    b.append(list(map(int, input().split())))

ans = [[0] * k for _ in range(n)]

for i in range(n):
    for j in range(k):
        for t in range(m):
            ans[i][j] += a[i][t] * b[t][j]

for row in ans:
    print(*row)

# t에 대한 규칙만 찾으면 간단한 문제
# 마지막 출력쪽에 *(언패킹)도 파이썬 문법 참고할것!