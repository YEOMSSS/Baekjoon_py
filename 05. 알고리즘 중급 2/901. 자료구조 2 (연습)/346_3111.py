# Authored by : marigold2003
# Date : 2026-12-02
# Link : https://www.acmicpc.net/problem/3111


import sys

input = sys.stdin.readline


# [Summary] 검열

# T에 A가 없으면 알고리즘을 종료한다.
# T에서 처음 등장하는 A를 찾은 뒤, 삭제한다.
# T에 A가 없으면 알고리즘을 종료한다.
# T에서 마지막으로 등장하는 A를 찾은 뒤, 삭제한다.
# 1번으로 돌아간다.

# A와 T는 알파벳 소문자로만 이루어져 있고, A는 최대 25자, T는 최대 300,000자이다.


def main() -> None:

    # [Ideas]

    # 음, 문자열 폭발 풀듯 풀면 안 되나?
    # 어!!!!!!!! 괜히 뒤에서부터 하는 과정이 있는게 아니구나.
    # ababacccababa 에서 aba를 털 때
    # 앞에서부터 없애면 bacccba가 남아버린다.
    # 우리가 원하는 건 bacccab라는 것이지.

    # 그러면 그냥 stack으로 처음부터 끝까지 순회하기는 좀 애매.
    # 그럼 뒤집은 stack이라는 것이지, deque 쓰면 될지도?
    # 아니면 스택을 두 개 쓰는 거지. 왼쪽부터 넣는거랑 오른쪽부터 넣는거.

    # 왼쪽에서 한번 터지면 인덱스 기록하고 오른쪽부터 터트리는 방식으로.
    # 그러다가 인덱스 만나면 끝. 이거 투포인터네요.

    ##########

    target = list(input().rstrip())
    target_rev = target[::-1]
    string = list(input().rstrip())

    t_len = len(target)
    s_len = len(string)

    if s_len < t_len:
        print("".join(string))
        return

    left_stack = []
    right_stack = []
    left_p = 0
    right_p = s_len - 1

    def left_bomb(l, r):

        while l <= r:
            ch = string[l]

            left_stack.append(ch)
            l += 1

            if left_stack[-1] != target[-1]:
                continue

            if left_stack[-t_len:] != target:
                continue

            for _ in range(t_len):
                left_stack.pop()
            return l

        return l

    def right_bomb(l, r):

        while l <= r:
            ch = string[r]

            right_stack.append(ch)
            r -= 1

            if right_stack[-1] != target_rev[-1]:
                continue

            if right_stack[-t_len:] != target_rev:
                continue

            for _ in range(t_len):
                right_stack.pop()
            return r

        return r

    while True:
        if left_p > right_p:
            break
        left_p = left_bomb(left_p, right_p)

        if left_p > right_p:
            break
        right_p = right_bomb(left_p, right_p)

    for rch in right_stack[::-1]:
        left_stack.append(rch)

        if rch != target[-1]:
            continue
        if left_stack[-t_len:] != target:
            continue
        for _ in range(t_len):
            left_stack.pop()

    print("".join(left_stack))

    ##########

    return


# [Review]

# 반례가 좋다.
# 왼쪽부터 순서대로 없애는 게 안되는 경우가 있고
# 합쳤을때 한번 더 없애줘야 하는 경우도 있다.


if __name__ == "__main__":
    main()
