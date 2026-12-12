n = int(input())
k = 1

# k는 몇번째 대각선
while n > k:
    n -= k
    k += 1

if k % 2 == 0:
    print(f"{n}/{k-n+1}")
else:
    print(f"{k-n+1}/{n}")