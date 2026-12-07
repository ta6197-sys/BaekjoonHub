# 5. 리스트 > for 로 리스트 돌기 > 기준보다 작은 수
# 첫 줄에 정수 X, 둘째 줄에 정수들이 주어집니다. X보다 작은 수를 입력 순서대로 공백 구분해 출력하세요. 하나도 없으면 빈 줄을 출력합니다.
# 통과: 2026-12-07

n = int(input())
i = list(map(int, input().split()))
count = []
for a in range(1, len(i)+1):
  if i[a-1] < n:
    count.append(i[a-1])
print(*count)
