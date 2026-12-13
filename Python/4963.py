import sys

sys.setrecursionlimit(10000)

dx = [-1, -1, -1, 0, 0, 1, 1, 1]
dy = [-1, 0, 1, -1, 1, -1, 0, 1]


def dfs(x, y):
    visited[x][y] = 1

    for k in range(8):
        nx = x + dx[k]
        ny = y + dy[k]

        if 0 <= nx < h and 0 <= ny < w:
            if landmap[nx][ny] == 1 and visited[nx][ny] == 0:
                dfs(nx, ny)


while True:
    w, h = map(int, input().split())

    if w == 0 and h == 0:
        break

    landmap = [list(map(int, input().split())) for _ in range(h)]
    visited = [[0] * w for _ in range(h)]
    cnt = 0

    for i in range(h):
        for j in range(w):
            if landmap[i][j] == 1 and visited[i][j] == 0:
                dfs(i, j)
                cnt += 1

    print(cnt)