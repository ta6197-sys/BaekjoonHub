# 6. 문자열 > 글자 하나씩 다루기 > 모음 세기
# 영어 소문자 단어가 주어집니다. 모음(a, e, i, o, u)의 개수를 출력하세요.
# 통과: 2026-12-08

s = str(input())
count = ("a", "e", "i", "o", "u")
v = 0
for i in s:
  if i in count:
    v += 1
print(v)
