# 문제: 붙어 있지 않게 점검하기 (DP) (실버 4)
# 창고에 선반 N 개가 한 줄로 서 있고, 선반마다 점검 수당이 적혀 있습니다.
# 점검할 선반을 고르는데, 바로 옆에 붙어 있는 두 선반을 둘 다 고를 수는 없습니다.
#
# 받을 수 있는 수당 합의 최댓값을 구하세요.

"""
입력:
5
3 2 5 10 7
출력:
15
"""

# 1: A
# 2: A OR B
# 3: A + C OR B
# 4: A + C OR B + D
# 5: A + C + E OR B + D

def main():
    N = int(input())
    loc = list(map(int, input().split()))
    memo = [0] * (N + 1)
    memo[0] = loc[0]
    if N >= 2:
        memo[1] = max(loc[0], loc[1])
    
    for i in range(2, N):
        memo[i] = max(memo[i - 1], memo[i - 2] + loc[i])
           
    print(memo[N - 1])
    


if __name__ == "__main__":
    main()
