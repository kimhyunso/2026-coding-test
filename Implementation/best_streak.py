# 문제: 손익이 가장 큰 연속 기간 (DP) (실버 5)
# N 일 동안 창고의 하루 손익(이익은 +, 손해는 -)이 주어집니다.
# 연속한 며칠 을 골라 손익을 더할 때, 그 합의 최댓값 을 구하세요. (적어도 하루는 골라야 합니다)

"""
입력:
6
2 -8 3 -2 4 -10
출력:
5
"""

def main():
    N = int(input())
    memony = list(map(int, input().split()))
    dp = [-9999999] * (N + 1)
    dp[1] = memony[0]
    
    for i in range(2, N + 1):
        dp[i] = max(dp[i - 1] + memony[i - 1], memony[i - 1])
    
    print(max(dp))


if __name__ == "__main__":
    main()
