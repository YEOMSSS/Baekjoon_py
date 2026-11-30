# Authored by : marigold2003
# Date : 2026-11-30
# Link : https://www.acmicpc.net/problem/1927


import sys

input = sys.stdin.readline


# [Summary] 최소 힙

# 1. 배열에 자연수 x를 넣는다.
# 2. 배열에서 가장 작은 값을 출력하고, 그 값을 배열에서 제거한다.

# 자연수가 들어오면 1을 실행하고, 0이 들어오면 2를 실행한다.
# 명령은 최대 100K회 들어온다.


def main() -> None:

    # [Ideas]

    # heap으로 날먹하는 문제인거 같은데?
    # 파이썬은 기본적으로 min_heap으로 작동한다.

    # 스택을 이용해서 구현하는 거, 알지?
    # 그래서 그냥 스택을 힙처럼 사용하는 연산이다.

    # 완전이진트리라고 생각하고 새로운거 들어오면 끝에 붙여서
    # 자기 부모랑 비교를 반복해서 루트까지 올라가는거.

    # 삭제되면 뭐, 루트에 맨 끝에거 넣고 맨 끝 지우고
    # 자기 자식이랑 비교하면서 내려가면 되는거지.

    # 비트연산으로도 하기 좋을 것 같다.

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
            print(heappop(max_heap))
        else:
            heappush(max_heap, data)

    ##########

    return


# [Review]

# 파이썬은 기본이 최소힙으로 작동한다.
# 구현하는 방법도 알아두는게 물론 좋긴 함.

if __name__ == "__main__":
    main()
