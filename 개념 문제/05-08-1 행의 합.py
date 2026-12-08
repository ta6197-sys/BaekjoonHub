# 5. 리스트 > 2차원 리스트 > 행의 합
# 첫 줄에 행 수 N, 다음 N줄에 정수들이 주어집니다. 각 행의 합을 한 줄에 하나씩 출력하세요.
# 통과: 2026-12-08

n = int(input())
for x in range(1, n+1):
  a = list(map(int, input().split()))
  print(sum(a))
