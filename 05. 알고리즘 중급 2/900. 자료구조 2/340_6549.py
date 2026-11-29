# Authored by : marigold2003
# Date : 2026-11-29
# Link : https://www.acmicpc.net/problem/6549


import sys

input = sys.stdin.readline


# [Summary] 히스토그램에서 가장 큰 직사각형

# 히스토그램(N <= 100K)이 주어진다.
# 그릴 수 있는 가장 큰 직사각형의 크기를 반환하시오.


def main() -> None:

    # [Ideas]

    # 1개부터 10만개까지 구역을 나눌 수 있다.
    # 100K * (100K + 1) 개의 구역에서 각각 직사각형을 구해야 한다라...
    # 브루트포스로는 절대 풀 수 없음을 알 수 있다.

    # 그러면 다음 후보는 투 포인터이다.
    # 어떤 조건으로 왼쪽을 줄이고 오른쪽을 늘릴 것인가?
    # 일단, 하나 붙여서 더 커진다면 줄일 이유가 없다.
    # 음... 근데 범위 내 최솟값에 막대수를 곱하는 방법으로 하면
    # 줄여야 더 커지는 경우도 있겠네. 1 6 7 같은 케이스.
    # 저 경우는 이미 1 6에서부터 그냥 6만 있을때가 최댓값이니까.

    # 이게 자료구조에 있는 이유가 있을 것이라고 다시 생각해보자.
    # 스택에 하나씩 밀어 넣는다. 여기선 막대의 인덱스를 집어넣자.
    # 그리고 이 막대까지의 최대 직사각형 크기를 계속 갱신하는거지.

    # 확장이라고 생각해 보자... 더 긴 게 오면 확장이 가능하다.
    # 일단 긴 게 들어오면 더 긴 게 들어올 수도 있으니 계속 확장하자고.
    # 근데 더 짧은게 온다면... 그 막대길이가 최대가 되겠지.
    # 여기부터 더 짧은게 나올때까지 계속 pop을 하면서 직사각형을 재는 것이다.

    # 현재 막대 인덱스에서 스택에서 pop된 인덱스까지는
    # pop된 막대의 높이보다 전부 길기 때문에 그 높이만큼의 직사각형이 그려진다.
    # 이야, 어렵네 이거. 만약 스택이 남아있으면 그 인덱스까지도 pop된 막대보다 길었을 것이다.
    # 그러니까 pop되어서 스택에서 사라졌을 테니까. 그래서 그 인덱스도 곱해줘야 한다.
    # 그러면 현재 읽은 인덱스에서 1을 빼고, 거기서 스택top을 또 빼면 너비구나.

    # 만들고 보니 단조 스택의 형태가 되었다.
    # 스택이 오름차순으로 유지된다.

    ##########

    while True:

        data = list(map(int, input().split()))
        if data == [0]:
            return

        N = data[0]
        heights = data[1:] + [0]
        stack = []
        biggest = 0

        for idx, hei in enumerate(heights):

            while stack and heights[stack[-1]] > hei:
                h = heights[stack.pop()]
                if stack:
                    w = idx - stack[-1] - 1
                else:
                    w = idx
                biggest = max(biggest, h * w)

            stack.append(idx)

        print(biggest)

    ##########

    return


# [Review]

# 플레 자료구조 특
# 코드 자체는 꽤나 쉬움


if __name__ == "__main__":
    main()
