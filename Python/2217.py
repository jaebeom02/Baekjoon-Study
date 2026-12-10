# 백준 2217: 로프
import sys


def main():
    input = sys.stdin.buffer.readline
    n = int(input())
    ropes = sorted((int(input()) for _ in range(n)), reverse=True)
    # 강한 로프부터 k개를 고르면, 가장 약한 로프가 전체 중량을 결정한다.
    print(max(weight * k for k, weight in enumerate(ropes, start=1)))


if __name__ == "__main__":
    main()
