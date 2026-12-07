# 5. 리스트 > for 로 리스트 돌기 > 특정 값 개수
# 첫 줄에 정수들이 주어지고, 둘째 줄에 찾을 정수 v가 주어집니다. v가 몇 번 나오는지 for 문으로 세어 출력하세요.
# 통과: 2026-12-07

i = list(map(int, input().split()))
n = int(input())
a = 0
for x in i:
  if x == n:
    a += 1
print(a)
