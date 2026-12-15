# 문제: 창고 최단 경로 (실버 2)
# N×M 칸 창고에서 피킹 로봇이 맨 왼쪽 위 칸 (1,1) 에서 맨 오른쪽 아래 칸 (N,M) 까지 가려고 합니다.
# `.` 은 지나갈 수 있는 칸, `#` 은 선반이라 지나갈 수 없는 칸입니다.
#
# 로봇은 한 번에 상하좌우로 한 칸 움직입니다. 최소 몇 번 움직여야 도착하는지 구하세요.
# 도착할 수 없으면 -1 을 출력합니다.

"""
입력:
4 4
..#.
#...
..#.
.#..
출력:
6
"""

from collections import deque

def main():
    N, M = map(int, input().split())
    grid = [input() for _ in range(N)]
    direction = ((1, 0), (-1, 0), (0, 1), (0, -1))
    dist = [[-1] * M for _ in range(N)]
    
    print(bfs(0, 0, grid, N, M, direction, dist)) 

def bfs(sr, sc, grid, N, M, direction, dist):
    dist[sr][sc] = 0
    q = deque([(sr, sc)])

    while q:
        r, c = q.popleft()
        
        for dr, dc in direction:
            nr, nc = r + dr, c + dc                
            if 0 <= nr < N and 0 <= nc < M and grid[nr][nc] != '#' and dist[nr][nc] == -1:
                dist[nr][nc] = dist[r][c] + 1
                q.append((nr, nc))                
    return dist[N - 1][M - 1]

   
if __name__ == "__main__":
    main()
