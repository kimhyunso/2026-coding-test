# 문제: 재고 부족 알림 (브론즈 2)
# 상품마다 `이름`, `현재 재고`, `최소 재고`가 주어집니다.
# 현재 재고가 최소 재고보다 적은 상품의 이름을 입력 순서대로 출력하세요.
# 그런 상품이 하나도 없으면 `NONE` 을 출력합니다.

"""
입력:
4
apple 3 5
banana 10 10
cherry 0 1
date 7 2
출력:
apple
cherry
"""

result = []

def main():
    name, stock, min_stock = input().split()
    if int(stock) < int(min_stock):
        result.append(name)
    
        

if __name__ == "__main__":
    loop = int(input())
    
    for _ in range(loop):
        main()
        
    if len(result) > 0:
        print(*result, sep="\n")
    else:
        print('NONE')
