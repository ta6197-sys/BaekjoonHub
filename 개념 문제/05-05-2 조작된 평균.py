# 5. 리스트 > sum, max, min, sorted > 조작된 평균
# 한 줄에 점수들이 주어집니다. 최고점을 M이라 할 때 모든 점수를 `점수/M*100` 으로 바꾼 새 평균을 소수 둘째 자리까지 출력하세요.
# 통과: 2026-12-07

i = list(map(int, input().split()))
a = []
for x in i:
  y = x/max(i)*100
  a.append(y)
b = sum(a)/len(a)
print(f"{b:.2f}")
