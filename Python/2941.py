# 처음 풀이
# kro_word = ['c=', 'c-', 'dz=', 'd-', 'lj', 'nj', 's=', 'z=']
# word = input()
# cnt = 0

# for i in range(len(word)):
#     if word[i] in ('=', '-', 'j'):
#         if i >= 1:
#             tmp = word[i - 1] + word[i]
#             if i >= 2 and word[i - 1] == 'z' and word[i - 2] == 'd':
#                 tmp = word[i - 2] + word[i - 1] + word[i]
#                 if tmp in kro_word:
#                     cnt -= 1
#             if tmp in kro_word:
#                 continue
#             else:
#                 cnt += 1
#         else:
#             cnt += 1
#     else:
#         cnt += 1

# print(cnt)

kro_word = ['c=', 'c-', 'dz=', 'd-', 'lj', 'nj', 's=', 'z=']
words = input()

for word in kro_word:
    words = words.replace(word, '*')

print(len(words))