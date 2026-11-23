# Authored by : marigold2003
# Date : 2026-11-23
# Link : https://www.acmicpc.net/problem/2151


import sys

input = sys.stdin.readline


# [Summary] 거울 설치

# 1. 거울의 방향은 / or \
# 2. 문에 인접한 '.' or '!'은 1개 이상 4개 이하
# 3. 빛의 방향은 상하좌우

# 한 쪽 문에서 다른 쪽 문을 볼 수 있도록
# 설치해야 하는 거울의 최소 개수를 구하시오.
# 거울의 개수는 무한하며, 무조건 가능한 경우만 주어진다.


def main() -> None:

    # [Ideas]

    # 가다가 !을 만나면 거울을 설치하는 걸 반복하면 될라나?
    # 근데 이런 문제 특징이, 거울을 설치하지 않은 경우가 씹혀.
    # 뒤에 설치한 거울이 앞에서 그냥 가는 최단경로를 방해하기도 한다.

    # 그러면, 일단 앞에서 진행되는 걸 마무리 한 후에 거울을 설치해야 한다.
    # 앞에서 벽에 도착하지 못함이 확인된 후 거기에 거울을 설치하자.

    # 잠깐만, 그냥 이 칸까지 도착한 최소 거울 개수를 세는 거 아니냐?
    # 01bfs네 이거. 같은 칸에 같은 방향으로 빛이 도달할 때 왼쪽으로 append하자.

    # 그럼 bfs를 뭘로 돌려야되냐, 좌표, 빛 방향, 사용한 거울 갯수.
    # visited에다가 거울 갯수로 세면 안 되나?

    ##########

    from collections import deque

    N = int(input())

    board = [list(input().rstrip()) for _ in range(N)]

    door = []
    for i in range(N):
        for j in range(N):
            match board[i][j]:
                case "#":
                    door.append((i, j))

    # 0상 1하 2좌 3우
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def bfs(start, end, dir):
        deQue = deque()
        visited = [[2501 for _ in range(N)] for _ in range(N)]

        deQue.append((start[0], start[1], 0, dir))
        visited[start[0]][start[1]] = 0

        while deQue:
            r, c, mcnt, dir = deQue.popleft()
            if (r, c) == end:
                return mcnt

            dr, dc = directions[dir]
            nr, nc = r + dr, c + dc

            if nr < 0 or nc < 0:
                continue
            if nr >= N or nc >= N:
                continue
            if board[nr][nc] == "*":
                continue
            if visited[nr][nc] < mcnt:
                continue
            if board[nr][nc] == "!":
                deQue.appendleft((nr, nc, mcnt, dir))
                if dir == 0 or dir == 1:
                    dir = 2
                else:
                    dir = 0
                deQue.append((nr, nc, mcnt + 1, dir))
                deQue.append((nr, nc, mcnt + 1, dir + 1))

            else:
                deQue.appendleft((nr, nc, mcnt, dir))

        return 2501

    result = 2501
    for dir in range(4):
        result = min(result, bfs(door[0], door[1], dir))

    print(result)

    ##########

    return


# [Review]

# 아무래도 빛이 직진하는 경우를 최우선적으로 처리해야 하겠지.
# 거울을 안 쓰니까 말이야, 얘는 무조건 먼저 처리해도 된다.
# 그러면 자연스럽게 덱에 사용한거울순으로 오름차순이 된다.


if __name__ == "__main__":
    main()
