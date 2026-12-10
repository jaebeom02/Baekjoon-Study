# 백준 1049: 기타줄
import sys


def main():
    input = sys.stdin.buffer.readline
    n, m = map(int, input().split())
    prices = [tuple(map(int, input().split())) for _ in range(m)]
    pack = min(price[0] for price in prices)
    single = min(price[1] for price in prices)
    # 낱개만 구매, 묶음과 낱개 혼합, 묶음만 초과 구매를 비교한다.
    print(min(n * single, (n // 6) * pack + (n % 6) * single,
              ((n + 5) // 6) * pack))


if __name__ == "__main__":
    main()
