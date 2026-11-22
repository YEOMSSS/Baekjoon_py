# Authored by : marigold2003
# Date : 2026-11-22
# Link : https://www.acmicpc.net/problem/4991


import sys

input = sys.stdin.readline


# [Summary] 로봇 청소기

# 방은 w*h(<=20)칸 2차원 배열이다.
# 로봇청소기는 인접 칸으로만 움직이며, 가구를 뛰어넘을 수 없다.
# 로봇청소기가 모든 더러운 칸을 방문하는 최소 이동횟수를 출력하시오.
# 더러운 칸은 최대 10개이다.


def main() -> None:

    # [Ideas]

    # bfs를 이용해서 경로를 구할 수 있는가?
    # 로봇청소기의 위치를 기준으로 해서 가장 가까운 먼지를 선택하기?

    # 그렇지만 이 문제는 그리디가 절대 아닌게,
    # 현재 가장 가까운 먼지만 찾다가는 지그재그로 비효율적인 동선이 나온다.

    # 배열이 이렇게 작은 이유가 분명이 있을 것이다. 방문이 필요한 칸도 10칸뿐.
    # 그럼 이걸 정점으로 하고 정점간 최소거리를 가중치로 하면 되는거잖아?
    # 그거만 구해서 그래프 배열로 만들어두면 되네.
    # 마지막에 그걸 가지고 로봇청소기에서 출발하는 최소경로 구하면 끝.

    ##########

    from collections import deque
    from itertools import permutations

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    # start에서 target까지의 경로.
    def bfs(R, C, board, sr, sc, tr, tc):
        queue = deque()
        visited = [[False for _ in range(C)] for _ in range(R)]

        queue.append((sr, sc))
        visited[sr][sc] = True

        count = 0
        while queue:
            for _ in range(len(queue)):

                r, c = queue.popleft()

                if r == tr and c == tc:
                    return count

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if nr < 0 or nc < 0:
                        continue
                    if nr >= R or nc >= C:
                        continue
                    if board[nr][nc] == "x":
                        continue
                    if visited[nr][nc]:
                        continue

                    queue.append((nr, nc))
                    visited[nr][nc] = True

            count += 1

        return -1

    def func():
        C, R = map(int, input().split())
        if not R and not C:
            return False

        board = [list(input()) for _ in range(R)]

        dirts = []
        for i in range(R):
            for j in range(C):
                match board[i][j]:
                    case "o":
                        robot_start = (i, j)
                    case "*":
                        dirts.append((i, j))

        dirt_cnt = len(dirts)
        if not dirt_cnt:
            return 0

        # 먼지에서 먼지까지의 거리들
        dirt_graph = [[0 for _ in range(dirt_cnt)] for _ in range(dirt_cnt)]

        for i in range(dirt_cnt):
            for j in range(i + 1, dirt_cnt):

                dirt_graph[i][j] = bfs(
                    R, C, board, dirts[i][0], dirts[i][1], dirts[j][0], dirts[j][1]
                )
                dirt_graph[j][i] = dirt_graph[i][j]

        # 로봇청소기에서 먼지까지의 거리들
        robot_dists = []
        for i in range(dirt_cnt):
            temp = bfs(
                R, C, board, robot_start[0], robot_start[1], dirts[i][0], dirts[i][1]
            )
            if temp == -1:
                return -1
            robot_dists.append(temp)

        result = 10**12
        perms = permutations(range(dirt_cnt))
        for perm in perms:
            temp = robot_dists[perm[0]]
            for i in range(dirt_cnt - 1):
                temp += dirt_graph[perm[i]][perm[i + 1]]
            result = min(result, temp)

        return result

    while True:
        answer = func()
        if answer is False:
            return
        print(answer)

    ##########

    return


# [Review]

# 재활이 조금씩 되고 있다.
# 먼지에서 먼지까지의 최단거리를 bfs로 구해놓고
# 모든 먼지를 방문하는 경우의 수를 순열로 완탐하기.


if __name__ == "__main__":
    main()
