# Authored by : marigold2003
# Date : 2026-12-26
# Link : https://www.acmicpc.net/problem/14425


import sys

input = sys.stdin.readline


# [Summary] 문자열 집합

# 총 N개의 문자열로 이루어진 집합 S가 주어진다.
# 입력으로 주어지는 M개의 문자열 중에서 집합 S에 포함되어 있는 것이
# 총 몇 개인지 구하는 프로그램을 작성하시오.


def main() -> None:

    # [Ideas]

    # 이건 set 집합으로 in을 사용하면 될 듯.

    ##########

    N, M = map(int, input().split())

    ndict = set()
    for _ in range(N):
        ndict.add(input().rstrip())

    result = 0
    for _ in range(M):
        if input().rstrip() in ndict:
            result += 1

    print(result)

    ##########

    return


# [Review]

# 간단 간단


if __name__ == "__main__":
    main()
