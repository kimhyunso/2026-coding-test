# 문제: 빈 구역 세기 (실버 1)
# N×M 칸 창고 지도가 주어집니다. `.` 은 빈 칸, `#` 은 선반입니다.
# 빈 칸끼리 상하좌우로 붙어 있으면 같은 구역입니다. (대각선은 붙은 것이 아닙니다.)
#
# 빈 구역이 몇 개인지, 그리고 가장 넓은 구역의 칸 수를 구하세요.

"""
입력:
5 5
..#..
.##..
#...#
##.##
..#..
출력:
4
8
"""

from collections import deque

N, M = map(int, input().split())

grid = [input() for _ in range(N)]
dist = [[-1] * M for _ in range(N)]

empty_area_cnt = 0

D4 = ((1, 0), (-1, 0), (0, 1), (0, -1))

def bfs(sr, sc):
    size = 0
    dist[sr][sc] = 0 
    q = deque([(sr, sc)])
    
    while q:
        r, c = q.popleft()
        size += 1
        for dr, dc in D4:
            nr, nc = r + dr, c + dc
            if 0 <= nr < N and 0 <= nc < M and grid[nr][nc] != '#' and dist[nr][nc] == -1:
                dist[nr][nc] = dist[r][c] + 1   # 넣을 때 방문 표시
                q.append((nr, nc))
    return size

max_area_cnt = 0

for i in range(N):
    for j in range(M):
        if grid[i][j] == '.' and dist[i][j] == -1:
            empty_area_cnt += 1     
            max_area_cnt = max(bfs(i, j), max_area_cnt)
print(empty_area_cnt)
print(max_area_cnt)
