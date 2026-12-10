# 백준 1026: 보물
import sys


def main():
    input = sys.stdin.buffer.readline
    n = int(input())
    a = sorted(map(int, input().split()))
    b = list(map(int, input().split()))
    # B의 큰 값이 있는 위치에 A의 작은 값을 배치한 결과를 계산한다.
    order = sorted(range(n), key=lambda i: b[i], reverse=True)
    print(sum(a[i] * b[index] for i, index in enumerate(order)))


if __name__ == "__main__":
    main()
