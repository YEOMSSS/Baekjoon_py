# Authored by : marigold2003
# Date : 2026-11-26
# Link : https://www.acmicpc.net/problem/17141


import sys

input = sys.stdin.readline


# [Summary] 연구소 2

# 1은 벽이고, 0과 2는 빈칸이며 2에는 바이러스를 놓을 수 있다.
# 바이러스는 1초가 지나면 상하좌우로 복제된다.
# N*N(<= 50) board와 놓을 수 있는 바이러스의 수(<=10)가 주어질 때
# 모든 빈 칸이 바이러스가 되는 최소 시간을 출력하시오.

# 이 때, 2의 개수는 바이러스의 수보다 크거나 같고 10보다 작거나 같다.


def main() -> None:

    # [Ideas]

    # 이런 유형의 문제를 풀었던 듯한 기억이 남.
    # 큐에다가 바이러스를 다 때려 박으면 된다.
    # 바이러스는 최대한 많이 집어넣는 편이 좋지 않나?
    # 2의 개수에서 바이러스를 선택만 잘 해주면 될 듯. 조합을 이용하자.

    ##########

    from collections import deque
    from itertools import combinations
    from copy import deepcopy

    # 보드크기, 바이러스수
    N, M = map(int, input().split())
    board = [list(map(int, input().split())) for _ in range(N)]

    cand_cnt = 0
    virus_cands = []
    walls = [[False for _ in range(N)] for _ in range(N)]
    for i in range(N):
        for j in range(N):
            curr = board[i][j]
            if curr == 2:
                virus_cands.append((i, j))
                cand_cnt += 1
            elif curr == 1:
                walls[i][j] = True

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def bfs(cands, visited):
        queue = deque()

        for cand in cands:
            queue.append(cand)
            visited[cand[0]][cand[1]] = True

        count = 0
        while queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if nr < 0 or nc < 0:
                        continue
                    if nr >= N or nc >= N:
                        continue
                    if visited[nr][nc]:
                        continue

                    queue.append((nr, nc))
                    visited[nr][nc] = True

            count += 1

        for row in visited:
            if False in row:
                return 99999

        return count - 1

    result = 99999
    for comb in combinations(virus_cands, M):
        visited = deepcopy(walls)
        result = min(result, bfs(comb, visited))

    print(-1 if result == 99999 else result)

    ##########

    return


# [Review]

# 깊은 복사를 이용해 벽이 담긴 2차원배열을 찍어낸다.
# 이후 조합으로 구한 모든 바이러스를 놓는 경우로 bfs 돌리기


if __name__ == "__main__":
    main()
