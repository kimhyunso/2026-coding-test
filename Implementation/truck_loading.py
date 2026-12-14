# 문제: 트럭 싣기 (브론즈 1)
# 주문 상자 N 개를 주어진 순서대로 트럭에 싣습니다. 트럭 한 대에는 무게 합이 C 이하까지 실을 수 있습니다.
#
# - 지금 트럭에 다음 상자를 실어도 C 를 넘지 않으면 → 그대로 싣습니다.
# - 넘으면 → 지금 트럭은 출발하고, 새 트럭에 그 상자부터 싣습니다.
#
# 필요한 트럭 수를 구하세요. (상자 하나의 무게는 C 이하라서 늘 실을 수 있습니다.)

"""
입력:
6 10
4 3 5 2 6 1
출력:
3
"""

from collections import deque

def main(truc):
    order_list = deque(map(int, input().split()))
    cur_weight = order_list.popleft()
    nex_weight = 0
    truc_count = 0
    
    while order_list:
        nex_weight = order_list.popleft()
        
        if cur_weight + nex_weight > truc:
            truc_count += 1
            cur_weight = nex_weight
        else:
            cur_weight += nex_weight
    
    print(truc_count + 1)
        
if __name__ == "__main__":
    order_box, truc = map(int, input().split())
    main(truc)
