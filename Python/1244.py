# 1244
n = int(input())
switch = [0] + list(map(int, input().split()))
student = int(input())

for _ in range(student):
    sex, number = map(int, input().split())

    # 남자일때
    if sex == 1:
        for i in range(number, n + 1, number):
            switch[i] = 1 - switch[i]

    # 여자일때
    else:
        switch[number] = 1 - switch[number]  # 일단 지정 위치 반전시키고
        i = 1  # i는 중심으로 부터 떨어진 거리로 놓고 풀자.

        while number - i >= 1 and number + i <= n:
            if switch[number - i] != switch[number + i]:
                break

            switch[number - i] = 1 - switch[number - i]
            switch[number + i] = 1 - switch[number + i]

            i += 1

for i in range(1, n + 1):
    print(switch[i], end=' ')

    if i % 20 == 0:
        print()

# 무식하게도 반전 시킬 때 1에서 자신을 빼서 반전시킬 생각을 못함..