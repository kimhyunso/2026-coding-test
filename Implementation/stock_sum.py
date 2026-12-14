# 문제: 재고 합계 (브론즈 5)
# 창고에 상품이 N 종류 있습니다. 종류마다 재고 수량이 주어질 때, 전체 재고 수량의 합을 구하세요.

"""
입력:
3
10 20 30
출력:
60
"""

result = 0

def main():
    input()
    qtys = list(map(int, input().split()))
    return sum(qtys)

if __name__ == "__main__":
    result = main()
    print(result)
