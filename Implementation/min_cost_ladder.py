# 문제: 힘이 가장 적게 드는 사다리 (DP) (브론즈 1)
# N 칸짜리 사다리의 칸마다 밟을 때 드는 힘 이 적혀 있습니다. 바닥(0 칸, 힘 0)에서 출발해
# 한 번에 1 칸 또는 2 칸 올라가며, 밟은 칸의 힘을 모두 더합니다. 맨 위 N 칸은 반드시 밟습니다.
#
# 맨 위까지 가는 데 드는 힘의 최솟값 을 구하세요.

"""
입력:
4
10 15 20 5
출력:
20
"""

def main():
    N = int(input())
    floor = list(map(int, input().split()))
    memo = [0] * (N + 1)
    memo[1] = floor[0]
    if N >= 2:
        memo[2] = floor[1]
    
    for i in range(2, N + 1):
        memo[i] = min(memo[i - 1] , memo[i - 2]) + floor[i-1]
    
    print(memo[N])


if __name__ == "__main__":
    main()
