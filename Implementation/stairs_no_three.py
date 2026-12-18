# 문제: 세 칸 연속은 못 밟는 점검 계단 (DP) (실버 3)
# 선반 점검용 계단이 N 칸 있고, 칸마다 점검 점수가 적혀 있습니다. 바닥(0 칸)에서 출발합니다.
#
# - 한 번에 1 칸 또는 2 칸 올라갑니다.
# - 연속한 세 칸을 모두 밟을 수는 없습니다. (바닥은 칸으로 치지 않습니다)
# - 맨 위 N 칸은 반드시 밟습니다.
#
# 밟은 칸의 점수 합의 최댓값을 구하세요.

"""
입력:
6
10 20 15 25 10 20
출력:
75
"""

# 10, 0, 0, 0, 0
# 10, 30, 15, 20


def main():
    N = int(input())
    steps = [0] + list(map(int, input().split()))
    dp = [0] * (N + 1)
    dp[1] = steps[1]
    if N >= 2:
        dp[2] = steps[1] + steps[2]
    
    
    for i in range(3, N + 1):        
        dp[i] = max(dp[i - 2] + steps[i], dp[i - 3] + steps[i - 1] + steps[i])
        
    print(dp[N])


if __name__ == "__main__":
    main()
