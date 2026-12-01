# Authored by : marigold2003
# Date : 2026-12-01
# Link : https://www.acmicpc.net/problem/1655


import sys

input = sys.stdin.readline


# [Summary] 가운데를 말해요

# 수열에 숫자가 하나씩 추가된다.
# 추가될 때마다 그 수열의 중간값을 출력하시오.
# 찍수개라면 둘 중 작은 수를 출력한다.

# 숫자는 최대 100K회 추가된다.


def main() -> None:

    # [Ideas]

    # 절반으로 나눈 힙을 유지하면 될 것 같은데.
    # left랑 right로 힙을 두 개 쓰면서,
    # left 안에 있는 개수를 right보다 하나 많거나 같게 유지한다.
    # left는 최대힙, right는 최소힙으로 사용하면서
    # left의 top을 계속 보면 되는 거지.

    ##########

    from heapq import heappush, heappop

    left_max_heap = [10001]
    right_min_heap = [10001]

    N = int(input())

    lcnt, rcnt = 0, 0

    for i in range(N):

        num = int(input())
        if num < right_min_heap[0]:
            heappush(left_max_heap, -num)
            lcnt += 1
        else:
            heappush(right_min_heap, num)
            rcnt += 1

        if lcnt < rcnt:
            heappush(left_max_heap, -heappop(right_min_heap))
            lcnt += 1
            rcnt -= 1

        if lcnt > i // 2 + 1:
            heappush(right_min_heap, -heappop(left_max_heap))
            lcnt -= 1
            rcnt += 1

        print(-left_max_heap[0])

    ##########

    return


# [Review]

# 힙을 이렇게도 사용할 수 있구나~ 싶은 문제.
# 반을 갈라서 개수를 관리하면 중간값도 쉽게 뽑아낼 수 있다.


if __name__ == "__main__":
    main()
