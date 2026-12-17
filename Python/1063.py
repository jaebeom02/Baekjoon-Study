# 1063
king, stone, n = input().split()
n = int(n)

kx = ord(king[0]) - ord('A') + 1
ky = int(king[1])
sx = ord(stone[0]) - ord('A') + 1
sy = int(stone[1])

moves = {
    'R': (1, 0),
    'RB': (1, -1),
    'B': (0, -1),
    'LB': (-1, -1),
    'L': (-1, 0),
    'LT': (-1, 1),
    'T': (0, 1),
    'RT': (1, 1)
}

for i in range(n):
    dx, dy = moves[input()]
    nx = kx + dx
    ny = ky + dy

    if nx > 0 and nx < 9 and ny > 0 and ny < 9:
        if nx == sx and ny == sy:
            n_sx = sx + dx
            n_sy = sy + dy

            if n_sx > 0 and n_sx < 9 and n_sy > 0 and n_sy < 9:
                sx = n_sx
                sy = n_sy
            else:
                continue

        kx = nx
        ky = ny

print(f"{chr(kx + ord('A') - 1)}{ky}")
print(f"{chr(sx + ord('A') - 1)}{sy}")

# dfs처럼 방향 설정을 하는데 딕셔너리로 명령어마다 저장해서 할 것!
# ord명령어 몰랐음! 처음 접근이 다소 어려웠음
# 그냥 숫자좌표로 생각한다하고 알파벳을 아스키코드를 이용해 숫자로 바꿀 것!