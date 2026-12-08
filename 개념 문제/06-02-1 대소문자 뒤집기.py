# 6. 문자열 > 대소문자, replace, strip > 대소문자 뒤집기
# 영어 단어가 주어집니다. 대문자는 소문자로, 소문자는 대문자로 바꿔 출력하세요. (`swapcase` 를 쓰지 말고 for 문으로)
# 통과: 2026-12-08

s = str(input())
a = ""
for i in s:
  if i == i.upper():
    i = i.lower()
    a += i
  elif i == i.lower():
    i = i.upper()
    a += i
print(a)
