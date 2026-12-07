# 5. 리스트 > sum, max, min, sorted > 최소와 최대
# 첫 줄에 N, 둘째 줄에 정수 N개가 주어집니다. 최솟값과 최댓값을 공백으로 구분해 출력하세요.
# 통과: 2026-12-07

n = int(input())
i = list(map(int, input().split()))
print(min(i), max(i))
