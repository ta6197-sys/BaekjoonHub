# 5. 리스트 > 2차원 리스트 > 표에서 최댓값 찾기
# 첫 줄에 N, M이 주어지고 다음 N줄에 정수 M개씩 주어집니다. 가장 큰 값과 그 위치(행, 열, 1부터 셈)를 출력하세요. 같은 값이 여러 개면 먼저 나온 것을 고릅니다.
# 통과: 2026-12-08

# n, m = map(int, input().split())
# arr = [list(map(int, input().split())) for _ in range(n)]
# a = max(map(max, arr))
# x, y = 0, 0

# for i in range(n):
#   for j in range(m):
#     if arr[i][j] == a:
#       a = arr[i][j]
#       x, y = i, j

# print(a)
# print(x + 1, y + 1)

n, m = map(int, input().split())

arr = [list(map(int, input().split())) for _ in range(n)]

value = arr[0][0]
x, y = 0, 0

for i in range(n):
    for j in range(m):
        if arr[i][j] > value:
            value = arr[i][j]
            x, y = i, j

print(value)
print(x+1, y+1)
