# 문제: 중복 요청 걸러내기 (실버 4)
# 서버에 저장 요청이 시간 순서대로 들어옵니다. 요청마다 `시각(초)`, `키`, `본문`이 있습니다.
#
# 키마다 마지막으로 저장(SAVED)된 시각과 본문을 기억합니다. 새 요청이 오면:
#
# - 처음 보는 키이거나, `지금 시각 - 마지막 저장 시각 >= T` 이면 → `SAVED` (기억을 이 요청으로 바꿈)
# - 그렇지 않고(T초 미만), 본문이 마지막 저장 본문과 같으면 → `REPLAY`
# - 그렇지 않고, 본문이 다르면 → `CONFLICT`
#
# `REPLAY` 와 `CONFLICT` 는 기억을 바꾸지 않습니다.

"""
입력:
6 10
1 A x
5 A x
8 A y
11 A y
12 B z
20 A y
출력:
SAVED
REPLAY
CONFLICT
SAVED
SAVED
REPLAY
"""

def main():
    N, T = map(int, input().split())
    memory = {}
    
    for _ in range(N):
        time, key, body = input().split()
        time = int(time)
        
        if key not in memory or time - memory[key][0] >= T:
            memory[key] = [time, body]
            print('SAVED')
        elif memory[key][1] == body:
            print('REPLAY')
        else:
            print('CONFLICT')
            
           

if __name__ == "__main__":
    main()
