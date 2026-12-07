# 5. 리스트 > for 로 리스트 돌기 > 가장 큰 값의 위치
# 한 줄에 서로 다른 정수들이 주어집니다. `max` 를 쓰지 말고 가장 큰 값과 그 위치(1부터 셈)를 한 줄씩 출력하세요.
# 통과: 2026-12-07

i = list(map(int, input().split()))
n = len(i)
c = -100
for x in i:
  if x > c:
    c = x

print(c)
print(i.index(c)+1)
