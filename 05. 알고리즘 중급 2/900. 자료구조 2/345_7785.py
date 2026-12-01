# Authored by : marigold2003
# Date : 2026-12-01
# Link : https://www.acmicpc.net/problem/7785


import sys

input = sys.stdin.readline


# [Summary] 회사에 있는 사람

# 사람 이름과 enter/leave가 주어진다.
# 현재 회사에 남아 있는 사람의 이름을 사전역순으로 출력하시오.


def main() -> None:

    # [Ideas]

    # 기 ~ 글
    # 밤새고 야근한 사람도 있을까? 없다치고 풀자.
    # enter를 해야 leave도 가능한 것이지.
    # 그냥 딕셔너리로 명부를 만들어 주자. True False로 저장하지 뭐.

    ##########

    N = int(input())
    emp = dict()

    for _ in range(N):
        ename, estate = input().split()

        if ename not in emp:
            emp[ename] = False

        if estate[0] == "e":
            emp[ename] = True
        else:
            emp[ename] = False

    result = [name for name, is_present in emp.items() if is_present]
    result.sort(reverse=True)
    for ename in result:
        print(ename)

    ##########

    return


# [Review]

# 다르게도 풀 수 있을까? 근데 이게 제일 효율적인거 같긴 하네.


if __name__ == "__main__":
    main()
