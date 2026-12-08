# 5. 리스트 > 2차원 리스트 > 행렬 덧셈
# 첫 줄에 N, M이 주어지고, 다음 N줄은 행렬 A, 그다음 N줄은 행렬 B입니다. A+B를 같은 모양으로 출력하세요.
# 통과: 2026-12-08

n, m = list(map(int, input().split()))
arr = []
A = [list(map(int, input().split())) for _ in range(n)]
B = [list(map(int, input().split())) for _ in range(n)]

for i in range(n):
  for j in range(m):
    print(A[i][j] + B[i][j], end = " ")
  print()
