# 5. 리스트 > append 와 len > N개 모으기
# 첫 줄에 N, 다음 N줄에 정수가 하나씩 주어집니다. 모두 리스트에 append 한 뒤 `print(리스트)` 하세요.
# 통과: 2026-12-07

n = int(input())
nums = []
for _ in range(1, n+1):
  nums.append(int(input()))

print(nums)
