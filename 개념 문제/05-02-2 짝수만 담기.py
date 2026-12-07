# 5. 리스트 > append 와 len > 짝수만 담기
# 정수 N이 주어집니다. 1부터 N까지 중 짝수만 리스트에 담고, 리스트의 길이와 리스트를 한 줄씩 출력하세요.
# 통과: 2026-12-07

n = int(input())
nums = []
for i in range(1, n+1):
  if int(i)%2 == 0:
    nums.append(i)

print(len(nums))
print(nums)
