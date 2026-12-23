# 3085
n = int(input())
board = [list(input()) for _ in range(n)]
answer = 1


def check():
    max_cnt = 1

    for i in range(n):
        cnt = 1
        for j in range(1, n):
            if board[i][j] == board[i][j - 1]:
                cnt += 1
            else:
                cnt = 1

            max_cnt = max(cnt, max_cnt)

    for j in range(n):
        cnt = 1
        for i in range(1, n):
            if board[i][j] == board[i - 1][j]:
                cnt += 1
            else:
                cnt = 1
            max_cnt = max(cnt, max_cnt)
    return max_cnt


for i in range(n):
    for j in range(n):
        # 오른쪽하고 교환
        if j + 1 < n:
            board[i][j], board[i][j + 1] = board[i][j + 1], board[i][j]
            answer = max(answer, check())
            board[i][j], board[i][j + 1] = board[i][j + 1], board[i][j]
        # 아래쪽하고 교환
        if i + 1 < n:
            board[i][j], board[i + 1][j] = board[i + 1][j], board[i][j]
            answer = max(answer, check())
            board[i][j], board[i + 1][j] = board[i + 1][j], board[i][j]

print(answer)

# 생각은 잘 했으나 뭐부터 할 지 찬찬히 생각을 못함.
# 개수 세는 것부터 함수로 쪼개서 천천히 풀면 할만 한 문제!