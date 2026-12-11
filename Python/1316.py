n = int(input())
group_word = []

cnt = 0
count = 0

for i in range(n):
    word = input()
    group_word.append(word)

for i in range(n):
    tmp = []
    for j in range(len(group_word[i])):
        if group_word[i][j] in tmp and group_word[i][j - 1] != group_word[i][j]:
            cnt -= 1
            break
        else:
            tmp.append(group_word[i][j])
    cnt += 1

print(cnt)