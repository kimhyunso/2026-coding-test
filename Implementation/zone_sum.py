# 문제: 창고 구역 합계 (브론즈 2)
# 창고 바닥이 N×N 칸으로 나뉘어 있고, 칸마다 재고 수량이 적혀 있습니다.
# 위에서 r 번째 줄, 왼쪽에서 c 번째 칸을 (r, c) 라고 부릅니다. (번호는 1 부터)
#
# 세 정수 R, C, K 가 주어집니다. (R, C) 를 왼쪽 위, (N, N) 을 오른쪽 아래로 하는 직사각형 구역에서,
# K 의 배수가 아닌 수량만 더한 합을 구하세요. 그런 수가 없으면 0 을 출력합니다.

"""
입력:
3 2 2 2
1 2 3
4 5 6
7 8 9
출력:
14
"""

def main():
    N, R, C, K = map(int, input().split())
    maps = [list(map(int, input().split())) for _ in range(N) ]
    result = 0
   
    for i in range(R - 1, N):
        for j in range(C - 1, N):
            if maps[i][j] % K != 0:
                result += maps[i][j]
                 
    print(result)


if __name__ == "__main__":
    main()
