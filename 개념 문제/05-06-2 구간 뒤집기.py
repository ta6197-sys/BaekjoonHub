# 5. 리스트 > 슬라이싱으로 일부 자르기 > 구간 뒤집기
# 첫 줄에 정수들이, 둘째 줄에 i와 j(1부터 셈, i ≤ j)가 주어집니다. i번째부터 j번째까지를 뒤집은 결과를 공백 구분해 출력하세요.
# 통과: 2026-12-08

i = list(map(int, input().split()))
n = list(map(int, input().split()))
x = n[0] - 1
y = n[1] - 1

ans = i[:x] + i[x:y+1][::-1] + i[y+1:]
print(*ans)
