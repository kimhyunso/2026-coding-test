# 문제: 피킹 로봇 이동 (실버 5)
# N×N 칸 창고의 맨 왼쪽 위 칸에 피킹 로봇이 서 있습니다. 북쪽은 위, 남쪽은 아래, 동쪽은 오른쪽, 서쪽은 왼쪽입니다.
#
# 명령 (D, L) 이 Q 개 차례로 주어집니다.
# - D 방향(N·S·E·W)으로 한 칸씩 이동하는 것을 L 번 반복합니다.
# - 그 방향으로 칸이 없으면(창고 밖) 그 한 칸 이동은 하지 않고 제자리에 있습니다.
#
# 로봇이 다른 칸에서 어떤 칸으로 들어갈 때마다 그 칸을 1 번 방문한 것으로 셉니다.
# (처음 서 있는 것과 제자리에 머문 것은 방문이 아닙니다.)
#
# 모든 명령을 마친 뒤, 2 번 이상 방문한 칸의 개수를 출력하세요.

"""
입력:
3 3
E 2
W 2
E 1
출력:
1
"""

def main():
    N, Q = map(int, input().split())
    maps = [[0] * N for _ in range(N)]
    start_r, start_c = 0, 0
    result = 0
    
    move = {
        'E': (0, 1),
        'W': (0, -1),
        'S': (1, 0),
        'N': (-1, 0)
    }
    
    for _  in range(Q):
        direc, moved = input().split()
        moved = int(moved)
        
        y, x = move[direc]
       
        for _ in range(moved):
            nr, nc = start_r + y, start_c + x
            
            if 0 <= nr < N and 0 <= nc < N:
                start_r, start_c = nr, nc
                maps[start_r][start_c] += 1
            
    for i in range(N):
        for j in range(N):
            if maps[i][j] >= 2:
                result += 1
    print(result)  
   

if __name__ == "__main__":
    main()
