# 문제: 가장 많이 줍는 경로 (격자 DP) (실버 4)
# N×M 칸 창고 바닥의 칸마다 떨어진 상품 개수가 적혀 있습니다.
# 카트가 왼쪽 위 칸에서 출발해 오른쪽 아래 칸까지 가는데, 오른쪽 또는 아래로만 한 칸씩 움직입니다.
# 지나가는 칸(출발 칸과 도착 칸 포함)의 상품을 모두 줍습니다.
#
# 주울 수 있는 상품 수의 최댓값을 구하세요.

"""
입력:
3 3
1 3 1
1 5 1
4 2 1
출력:
12
"""

def main():
    N, M = map(int, input().split())
    maps = [list(map(int, input().split())) for _ in range(N)]
    dp = [[0] * M for _ in range(N)]
    dp[0][0] = maps[0][0]
    
    for i in range(N):
        for j in range(M):
            if i == 0 and j == 0:
                continue
            elif i == 0:
                dp[i][j] = dp[i][j - 1] + maps[i][j]
            elif j == 0:
                dp[i][j] = dp[i - 1][j] + maps[i][j]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]) + maps[i][j]
        

    print(dp[N-1][M-1])
    
    

if __name__ == "__main__":
    main()
