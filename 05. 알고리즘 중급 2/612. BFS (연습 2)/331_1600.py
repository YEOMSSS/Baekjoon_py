# Authored by : marigold2003
# Date : 2026-11-21
# Link : https://www.acmicpc.net/problem/1600


import sys

input = sys.stdin.readline


# [Summary] 말이 되고픈 원숭이

# 앞으로 한칸 대각선 양옆으로 한칸 가는 나이트의 움직임을 k회,
# 그리고 상하좌우로는 자유롭게 움직일 수 있다.
# 시작지에서 도착지로 가는 최소 동작수를 구하시오.

# 시작지는 좌상단, 도착지는 우하단이다.


def main() -> None:

    # [Ideas]

    # bfs 문제를 하도 오랜만에 푸니까...
    # 구현을 어떻게 하는지도 기억이 안나네.

    # 일단 나이트 움직임으로 보내는 좌표 8개랑.
    # 그리고 상하좌우로 움직이는 좌표 4개를 따로 묶어줘야겠다.
    # 패딩을 할라면 하겠는데, 나이트는 귀찮으니까 이번엔 분기로 자르자.

    ##########

    from collections import deque

    K = int(input())
    C, R = map(int, input().split())

    board = [list(map(int, input().split())) for _ in range(R)]

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    knight_dirs = [
        (-2, -1),
        (-2, 1),
        (2, -1),
        (2, 1),
        (-1, -2),
        (1, -2),
        (-1, 2),
        (1, 2),
    ]

    # visited 배열에 남은 kcnt 횟수를 집어넣는다.
    # kcnt가 더 많이 남은 상태로 도달했다면 도착 가능함.
    visited = [[-1 for _ in range(C)] for _ in range(R)]

    def bfs(sr, sc, K):
        queue = deque()

        queue.append((sr, sc, K))
        visited[sr][sc] = K

        count = 0

        while queue:
            for _ in range(len(queue)):

                r, c, kcnt = queue.popleft()

                if r == R - 1 and c == C - 1:
                    return count

                for dr, dc in directions:
                    nr, nc = r + dr, c + dc

                    if nr < 0 or nc < 0:
                        continue
                    if R <= nr or C <= nc:
                        continue
                    if board[nr][nc] == 1:
                        continue
                    if visited[nr][nc] >= kcnt:
                        continue

                    queue.append((nr, nc, kcnt))
                    visited[nr][nc] = kcnt

                if kcnt == 0:
                    continue
                for dr, dc in knight_dirs:
                    nr, nc = r + dr, c + dc

                    if nr < 0 or nc < 0:
                        continue
                    if R <= nr or C <= nc:
                        continue
                    if board[nr][nc] == 1:
                        continue
                    if visited[nr][nc] >= kcnt - 1:
                        continue

                    queue.append((nr, nc, kcnt - 1))
                    visited[nr][nc] = kcnt - 1

            count += 1

        return -1

    result = bfs(0, 0, K)

    print(result)

    ##########

    return


# [Review]

# 오랜만에 재활하니까 좋구만!!!
# 그래, 이게 그래프고 이게 bfs였지, 이거야.
# dir쓰고, def bfs 쓰고, visited 변형해서 굴리고.
# 이거지 이거, 재밌다 재밌어.


if __name__ == "__main__":
    main()
