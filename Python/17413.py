# 17413
s = input()

# 공백으로 구분
# tag는 단어가 아님(그러므로 당연히, tag안에 공백은 가능)
in_tag = False
word = ""  # 임시 단어 저장소
ans = ""  # 뒤집어서 얘한테 저장

for ch in s:
    if ch == '<':
        ans += word[::-1]
        word = ""
        ans += ch  # 지금 만난 <까지 챙겨줘야지
        in_tag = True
    elif ch == '>':
        ans += ch
        in_tag = False
    elif in_tag:
        ans += ch
    elif ch == ' ':
        ans += word[::-1]
        word = ""
        ans += ch
    else:
        word += ch

ans += word[::-1]

print(ans)