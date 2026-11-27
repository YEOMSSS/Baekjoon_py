# Authored by : marigold2003
# Date : 2026-11-27
# Link : https://www.acmicpc.net/problem/17142


import sys

input = sys.stdin.readline


# [Summary] 연구소 3

# 1은 벽이고, 0과 2는 빈칸이며 2에는 바이러스를 놓을 수 있다.
# 바이러스는 1초가 지나면 상하좌우로 복제된다.
# N*N(<= 50) board와 놓을 수 있는 바이러스의 수(<=10)가 주어질 때
# 모든 빈 칸이 바이러스가 되는 최소 시간을 출력하시오.

# 이 때, 2의 개수는 바이러스의 수보다 크거나 같고 10보다 작거나 같다.

# 근데 ㅆㅃ 비활성 바이러스는 또 뭐냐??
# https://acmicpc.net/board/view/128517
# 거지같은 문제 조건에 대한 추가설명.


def main() -> None:

    # [Ideas]

    # 이런 유형의 문제를 풀었던 듯한 기억이 남.
    # 큐에다가 바이러스를 다 때려 박으면 된다.
    # 바이러스는 최대한 많이 집어넣는 편이 좋지 않나?
    # 2의 개수에서 바이러스를 선택만 잘 해주면 될 듯. 조합을 이용하자.

    # 여기에서 비활성을 활성으로 바꾸는 시스템이 필요하지.
    # 만약 도착한 칸이 2라면 그 상하좌우를 넣어줘야 한다.
    # 근데 활성으로 바꾸는 게 중요한가? 어차피 그 칸에 확산되는거랑 동일한데?
    # 비활성 바이러스는 활성으로 바꾸지 않아도 괜찮은 거네.
    # 거쳐 가도 되고 거쳐가지 않아도 되는 칸이 추가된 셈이다.
    # 그 칸을 어떻게 처리해야 할 지 고민해보도록 하자.

    # 빈 칸의 숫자를 세어두고, 그만큼 확산시키면 성공인 거네.
    # 그런 방식으로 진행하면 비활성을 신경쓸 필요가 없다.
    # 2는 감염시킬 필요는 없지만, 지나가야 할 수도 있는 칸이다.

    ##########

    from collections import deque
    from itertools import combinations
    from copy import deepcopy

    # 보드크기, 바이러스수
    N, M = map(int, input().split())
    board = [list(map(int, input().split())) for _ in range(N)]

    virus_cands = []
    empty_cnt = 0
    walls = [[False for _ in range(N)] for _ in range(N)]
    for i in range(N):
        for j in range(N):
            curr = board[i][j]
            if curr == 2:
                virus_cands.append((i, j))
            elif curr == 1:
                walls[i][j] = True
            elif curr == 0:
                empty_cnt += 1

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def bfs(cands, visited, empty_cnt):
        if not empty_cnt:
            return 0

        queue = deque()

        for cand in cands:
            queue.append(cand)
            visited[cand[0]][cand[1]] = True

        count = 0
        while queue:
            count += 1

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

                    if board[nr][nc] == 0:
                        empty_cnt -= 1
                        if not empty_cnt:
                            return count

        return 99999

    result = 99999
    for comb in combinations(virus_cands, M):
        visited = deepcopy(walls)
        result = min(result, bfs(comb, visited, empty_cnt))

    print(-1 if result == 99999 else result)

    ##########

    return


# [Review]

# 깊은 복사를 이용해 벽이 담긴 2차원배열을 찍어낸다.
# 이후 조합으로 구한 모든 바이러스를 놓는 경우로 bfs 돌리기

# 모든 칸에 확산되었는지 확인하기 위해 empty_cnt를 추가로 사용한다.
# 은근히 어렵네? 17141도 이런 식으로 풀 수 있을 것 같다.
# 다만 이 경우는 2도 감염시킬 칸에 포함할 것.


if __name__ == "__main__":
    main()
