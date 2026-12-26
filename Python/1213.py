# 1213(실3)
from collections import Counter

s = input()
count = Counter(s)
odd_cnt = 0

for num in count.values():
    if num % 2 != 0:
        odd_cnt += 1

left = ""
middle = ""

if odd_cnt > 1:
    print("I'm Sorry Hansoo")

else:
    for ch in sorted(count):
        left += ch * (count[ch] // 2)

        if count[ch] % 2 != 0:
            middle = ch
    print(left + middle + left[::-1])

# 개수에 집중할 것!
# 가운데 기준 점은 생각했으니 좌우를 개수로 분배할 것을 생각해내야함