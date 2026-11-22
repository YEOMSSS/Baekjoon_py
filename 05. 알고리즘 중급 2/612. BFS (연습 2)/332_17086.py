# Authored by : marigold2003
# Date : 2026-11-22
# Link : https://www.acmicpc.net/problem/17086


import sys

input = sys.stdin.readline


# [Summary] 아기 상어 2

# N*M(<=50) 공간에 상어가 여러 마리 있고, 한 칸에 최대 한 마리 있다.
# 어떤 칸의 안전거리는 그 칸과 가장 거리가 가까운 상어와의 거리를 말한다.
# 거리는 다른 칸으로 가기 위해 지나야 하는 칸의 수이며
# 이동은 대각을 포함한 인접 8방향으로 가능하다.
# 안전거리가 가장 큰 칸을 구하시오.


def main() -> None:

    # [Ideas]

    # 많아봤자 2500칸이니까, 모든 칸에 대해서 검사할 수 있다.
    # bfs를 전체 칸에 대해 시행하면 됨.
    # dir에 8방향을 집어넣자.

    ##########

    from collections import deque

    R, C = map(int, input().split())
    board = [list(map(int, input().split())) for _ in range(R)]

    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1), (-1, -1), (-1, 1), (1, -1), (1, 1)]

    def bfs(sr, sc):

        queue = deque()
        visited = [[False for _ in range(C)] for _ in range(R)]

        queue.append((sr, sc))
        visited[sr][sc] = True

        count = 0

        while queue:
            for _ in range(len(queue)):

                r, c = queue.popleft()

                if board[r][c] == 1:
                    return count

                for dr, dc in dirs:
                    nr, nc = r + dr, c + dc

                    if nr < 0 or nc < 0:
                        continue
                    if nr >= R or nc >= C:
                        continue
                    if visited[nr][nc]:
                        continue

                    queue.append((nr, nc))
                    visited[nr][nc] = True

            count += 1

    result = -1
    for i in range(R):
        for j in range(C):
            result = max(result, bfs(i, j))

    print(result)

    ##########

    return


# [Review]

# 그래도 기초적인 bfs 정도는 가볍게 풀어야 한다.


if __name__ == "__main__":
    main()
