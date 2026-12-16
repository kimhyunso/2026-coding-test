# 문제: 날마다 쌓이는 재고 (DP 첫걸음) (브론즈 3)
# 창고에 N 일 동안 상품이 들어옵니다. i 번째 날 들어온 수량이 주어집니다 (나가는 상품은 없음).
# 각 날짜가 끝났을 때 창고에 쌓인 재고를 차례대로 출력하세요.

"""
입력:
4
3 5 2 4
출력:
3 8 10 14
"""

def main():
    N = int(input())
    qty_stock = list(map(int, input().split()))
    memo = [0] * (N + 1)
    memo[0] = qty_stock[0]
    
    for i in range(1, N):
        memo[i] = memo[i - 1] + qty_stock[i]
    
    for i in range(N):
        print(memo[i])


if __name__ == "__main__":
    main()
