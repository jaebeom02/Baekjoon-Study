# 1748(실4)
n = int(input())

tmp = n
cnt = 0
ans = 0

while tmp != 0:
    tmp = tmp // 10
    cnt += 1

while cnt != 0:
    ans += cnt * (n - 10 ** (cnt - 1) + 1)
    n = 10 ** (cnt - 1) - 1
    cnt -= 1

print(ans)

# 식에 대한 규칙을 찾는 문제라 못 찾으면 한 없이 시간이 끌림...
# 침착하게 좀 오래 걸려도 규칙을 찾으면 풀리니까 조급해하지말고 찾을 것