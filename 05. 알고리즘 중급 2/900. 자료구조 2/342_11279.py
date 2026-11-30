# Authored by : marigold2003
# Date : 2026-11-30
# Link : https://www.acmicpc.net/problem/11279


import sys

input = sys.stdin.readline


# [Summary] 최대 힙

# 1. 배열에 자연수 x를 넣는다.
# 2. 배열에서 가장 큰 값을 출력하고, 그 값을 배열에서 제거한다.

# 자연수가 들어오면 1을 실행하고, 0이 들어오면 2를 실행한다.
# 명령은 최대 100K회 들어온다.


def main() -> None:

    # [Ideas]

    # heap으로 날먹하는 문제인거 같은데?
    # 파이썬은 기본적으로 minheap임을 기억하자.

    ##########

    from heapq import heappush, heappop

    N = int(input())

    max_heap = []
    for _ in range(N):
        data = int(input())

        if data == 0:
            if not max_heap:
                print(0)
                continue
            print(-heappop(max_heap))
        else:
            heappush(max_heap, -data)

    ##########

    return


# [Review]

# 파이썬은 기본이 최소힙으로 작동하는 것을 기억하고
# push고 pop이고 -를 붙이는 걸 잊지 말자.


if __name__ == "__main__":
    main()
