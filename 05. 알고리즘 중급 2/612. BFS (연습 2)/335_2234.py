# Authored by : marigold2003
# Date : 2026-11-24
# Link : https://www.acmicpc.net/problem/2234


import sys

input = sys.stdin.readline


# [Summary] 성곽

# N*M(<=50) 인 board가 있다.
# 벽은 사이사이에 주어지며, 벽은 통과할 수 없다.
# 벽으로 둘러싸인 공간을 방이라고 한다.

# 방의 개수를 구하시오.
# 가장 넓은 방의 넓이를 구하시오.
# 벽을 하나 제거해서 얻을 수 있는 가장 넓은 방의 크기를 구하시오.


def main() -> None:

    # [Ideas]

    # 일단 섬 찾기랑 기본적으로 비슷한 냄새가 나는 문제이다.

    # 다만, 방을 찾으면서 동시에 어떤 방과 인접 해있는지 찾는 동작이 필요해보임.
    # 일단 첫 방은 그냥 찾겠다만, 그 다음 방부터는 인접 방을 찾아야겠다.
    # 어차피 섬찾기할때 전체 칸을 순회하긴 해야하니까,
    # 그 순서대로 돌면 자연스럽게 인접한 섬을 찾게 되겠지 뭐.

    # 아니면 그냥 두번 순회해도 되긴 함. 낭비는 좀 있긴한데
    # 결국 경계에 있는 섬이 뭔지 알아야 하긴 하니까.
    # bfs를 두번 돌리는 것도 아주 최악은 아닐지도 모르겠다.
    # 어차피 2500칸밖에 안되는데 큰 상관없다.

    # 근데 씨 무슨 벽 정보가 ㅋㅋ
    # 남동북서 로 벽 있으면 그 위치에 1 넣어서 이진수 만들어야되네.
    # ㄷ자로 돼있으면 북서남이니까 1011이라서 11인거

    ##########

    from collections import deque

    C, R = map(int, input().split())
    board = [list(map(int, input().split())) for _ in range(R)]

    # 서북동남으로 넣어서 비트관리를 편하게 하자.
    directions = [(0, -1), (-1, 0), (0, 1), (1, 0)]

    def wall_bfs(sr, sc, rid):
        queue = deque()

        queue.append((sr, sc))
        room_info[sr][sc] = rid

        rsize = 0
        while queue:
            r, c = queue.popleft()
            rsize += 1

            can_move = []
            for i in range(4):
                if board[r][c] & (1 << i):
                    continue
                can_move.append(i)

            for dir in can_move:
                nr, nc = r + directions[dir][0], c + directions[dir][1]

                if nr < 0 or nc < 0:
                    continue
                if nr >= R or nc >= C:
                    continue
                if room_info[nr][nc]:
                    continue

                queue.append((nr, nc))
                room_info[nr][nc] = rid

        return rsize

    # 방 분류
    room_info = [[0 for _ in range(C)] for _ in range(R)]
    room_size = [-1]
    room_id = 0
    for i in range(R):
        for j in range(C):
            if room_info[i][j]:
                continue
            room_id += 1
            room_size.append(wall_bfs(i, j, room_id))

    print(room_id)
    print(max(room_size))

    def bfs(sr, sc, rid):
        queue = deque()

        queue.append((sr, sc))
        visited[sr][sc] = True

        neis = set()
        while queue:
            r, c = queue.popleft()

            for dir in range(4):
                nr, nc = r + directions[dir][0], c + directions[dir][1]

                if nr < 0 or nc < 0:
                    continue
                if nr >= R or nc >= C:
                    continue

                if room_info[nr][nc] != rid:
                    neis.add(room_info[nr][nc])
                    continue
                if visited[nr][nc]:
                    continue

                queue.append((nr, nc))
                visited[nr][nc] = True

        return neis

    # 가장 큰 합쳐진 방의 크기 찾기
    visited = [[False for _ in range(C)] for _ in range(R)]
    result = 0
    for i in range(R):
        for j in range(C):
            if visited[i][j]:
                continue
            neighbors = bfs(i, j, room_info[i][j])
            biggest = max(room_size[n] for n in neighbors)
            result = max(result, biggest + room_size[room_info[i][j]])

    print(result)

    ##########

    return


# [Review]

# 분명 좀 더 효율적인 방법이 있을 것이다.
# 코드에서 논리가 겹치는 함수를 두 개나 만들고 있다.

# 대충 푼 티가 나는 코드라고 평할 수 있겠다.


if __name__ == "__main__":
    main()
