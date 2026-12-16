# 문제: 선반 사다리 오르기 (DP) (브론즈 1)
# 창고 선반에 N 칸짜리 사다리가 있습니다. 작업자는 바닥(0 칸)에서 출발해 맨 위 N 칸까지 올라갑니다.
# 한 번에 1 칸 또는 2 칸 올라갈 수 있습니다.
#
# 올라가는 순서가 다르면 다른 방법입니다. 맨 위까지 올라가는 방법은 모두 몇 가지일까요?

"""
입력:
4
출력:
5
"""

def main():
   N = int(input())
   step_up = [0] * (N + 2)
   step_up[1] = 1
   step_up[2] = 2
   
   for i in range(3, N + 1):
       step_up[i] = step_up[i - 1] + step_up[i - 2]
   
   
   print(step_up[N])

if __name__ == "__main__":
    main()
