# 문제: 연속으로 늘어난 날 (DP) (브론즈 2)
# N 일 동안의 하루 출고량이 주어집니다.
# 바로 전날보다 출고량이 많은 날 이 이어지는 구간 중, 가장 긴 구간의 날 수 를 구하세요.
# (구간의 첫날은 전날과 비교하지 않습니다. 하루짜리 구간 길이는 1)

"""
입력:
8
3 4 6 2 5 7 9 1
출력:
4
"""

def main():
    N = int(input())
    days = list(map(int, input().split()))
    memo = [0] * (N + 1)
    
    for i in range(1, N):
        if days[i - 1] < days[i]:
            memo[i - 1] = memo[i - 2] + 1
    
    print(max(memo) + 1)
    
    


if __name__ == "__main__":
    main()
