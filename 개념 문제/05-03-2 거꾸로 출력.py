# 5. 리스트 > 한 줄 입력을 리스트로 > 거꾸로 출력
# 첫 줄에 N, 둘째 줄에 정수 N개가 주어집니다. 입력의 역순으로 공백 구분해 출력하세요.
# 통과: 2026-12-07

n = int(input())
i = list(map(int, input().split()))
a = []
for b in range(1, n+1):
  a.append(i[-b])
print(*a)
