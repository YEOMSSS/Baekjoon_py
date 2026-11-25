# Authored by : marigold2003
# Date : 2026-11-25
# Link : https://www.acmicpc.net/problem/12906


import sys

input = sys.stdin.readline


# [Summary] 새로운 하노이 탑

# 막대가 A,B,C로 3개 있고, 원판이 10개 있다.
# 원판은 A,B,C로 3종류 있으며 막대와 짝을 이루도록 정리되어야 한다.
# 가장 위에 있는 원판만 옮길 수 있다.
# 정리하기 위해 움직여야 하는 최소 횟수를 구하시오.


def main() -> None:

    # [Ideas]

    # bfs로 풀어야 한다는 것을 몰랐어도 bfs로 풀었을까 싶음.
    # 원판이 10개이기 때문에 가능해 보인다.

    # 하나의 경우에서 6가지의 움직임이 가능하다.
    # 12 13 21 23 31 32 왼쪽에서 오른쪽으로 이동시키기.
    # 그러면 스택에 막대 3개의 정보째로 집어넣으면 되려나?

    # set로 visited를 처리하자.
    # 원판을 막대에 배치하는 경우의 수만큼이 방문하는 최악이 되는거고.
    # 그게 3**10 * 12C2니까 대충 3~4백만 경우. 가능할려나?

    # 그런데 어차피 A,B,C가 각각 몇개인지는 주어지는 셈이잖아.
    # 그러면 10! / 3!3!4! 하고 * 12C2 가 최악이겠네. 충분히할만함

    ##########

    from collections import deque

    sticks = []
    for _ in range(3):
        data = input().split()
        if int(data[0]):
            sticks.append(data[1])
        else:
            sticks.append("")

    # bfs안에서는 튜플로 굴리자.
    start = tuple(sticks)

    # 완성된 하노이 탑 구조 만들기
    temp = "".join(start)
    target = (
        "A" * temp.count("A"),
        "B" * temp.count("B"),
        "C" * temp.count("C"),
    )

    if start == target:
        print(0)
        return

    def bfs():
        queue = deque()
        visited = set()

        queue.append(start)
        visited.add(start)

        count = 0
        while queue:
            for _ in range(len(queue)):
                curr = queue.popleft()

                # 옮길 원반 정하기, 6경우
                for i in range(3):
                    # 원반이 있어야 옮길 수 있다.
                    if not curr[i]:
                        continue
                    for j in range(3):
                        if i == j:
                            continue

                        # 복사해온 후 원본 삭제
                        nxt = list(curr)
                        nxt[j] += nxt[i][-1]
                        nxt[i] = nxt[i][:-1]
                        nxt = tuple(nxt)

                        if nxt in visited:
                            continue

                        if nxt == target:
                            return count + 1

                        queue.append(nxt)
                        visited.add(nxt)

            count += 1

    print(bfs())

    ##########

    return


# [Review]

# bfs 응용이다. 세상에 격자만 존재하는 건 아니지.
# target을 찾아서 return하는 걸 큐에 넣기 전에 처리하는 습관을 들이자.
# 이 경우는 시작하자마자 동일한 경우를 처리해야 한다.


if __name__ == "__main__":
    main()
