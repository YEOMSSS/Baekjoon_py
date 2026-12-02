# Authored by : marigold2003
# Date : 2026-11-28
# Link : https://www.acmicpc.net/problem/9935


import sys

input = sys.stdin.readline


# [Summary] 문자열 폭발

# 문자열이 있다.
# 그 문자열이 폭발문자열을 포함하는 경우 그 부분을 삭제한다.
# 남은 문자열을 이어붙인 후 폭발문자열이 있으면 또 삭제한다.
# 폭발문자열이 포함되지 않을 때까지 반복해서 남은 부분을 확인하시오.

# 근데 문자열 길이가 최대 백만이다.


def main() -> None:

    # [Ideas]

    # 백만이나 되면, 전체 완탐을 반복하는 건 불가능하다.
    # 그래서 자료구조 문제인 것.
    # 스택을 활용하면 백만번만 쭉 읽고도 해결이 가능해 보인다.

    # 순서대로 밀어넣으면서 스택의 top이 폭발문자열이 되는지만 검사하면 된다.
    # 그러면 폭발 후 남은 문자열에 폭발문자열이 있어도 쉽게 해결 가능.

    # 아니면 폭발문자열의 맨 끝에있는 ch를 읽을때만 확인해도 될듯?

    ##########

    string = list(input().rstrip())
    target = list(input().rstrip())

    s_len = len(string)
    t_len = len(target)

    if s_len < t_len:
        print("".join(string))
        return

    stack = []

    for i in range(s_len):
        ch = string[i]
        stack.append(ch)

        # if i < t_len - 1:
        #     continue

        if stack[-1] != target[-1]:
            continue

        if stack[-t_len:] != target:
            continue

        for _ in range(t_len):
            stack.pop()

    print("".join(stack) if stack else "FRULA")

    ##########

    return


# [Review]

# 코드를 크게 크게 짜자.
# 분기를 하나하나 나누면 오히려 헷갈린다.
# 하나의 큰 반복문 안에서 다 해결하는 편이 좋다.

# #32132에서 힌트 얻기. target끝이 스택top이랑 같을때만 하면 된다.


if __name__ == "__main__":
    main()
