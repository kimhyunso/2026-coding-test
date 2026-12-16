# 문제: 최소 상자 수 (DP) (실버 5)
# 상품 N 개를 출고하려고 합니다. 상자는 3 개짜리와 5 개짜리 두 종류이고, 상자는 항상 꽉 채워야 합니다.
#
# 상품 N 개를 남김없이 담을 때 상자를 가장 적게 쓰면 몇 개일까요?
# 정확히 담을 수 없으면 -1 을 출력합니다.

"""
입력:
18
출력:
4
"""

# 1, 2, 

def main():
    N = int(input())
    memo = [-1] * (N + 6)
    memo[3] = 1
    memo[5] = 1    
   
    # 1, 2, 1, -1, 1  
    for i in range(6, N + 1):
        if memo[i - 3] == -1 and memo[i - 5] == -1:
            memo[i] = -1
        elif memo[i - 3] == -1 or memo[i - 5] == -1:
            memo[i] = max(memo[i - 3], memo[i - 5]) + 1
        else:
            memo[i] = min(memo[i - 3], memo[i - 5]) + 1
        
    print(memo[N])


if __name__ == "__main__":
    main()
