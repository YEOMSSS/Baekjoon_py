# Authored by : marigold2003
# Date : 2026-11-30
# Link : https://www.acmicpc.net/problem/1717


import sys

input = sys.stdin.readline


# [Summary] 집합의 표현

# {0}, {1}, ..., {n} 까지 n+1개의 집합이 있다.
# 두 원소가 같은 집합에 포함되어 있는지를 확인하는 연산을 수행하고자 한다.

# 0 a b는 a가 포함된 집합과 b가 포함된 집합을 합치는 연산이고
# 1 a b는 a와 b가 같은 집합에 속하는지 보는 연산이다.

# N은 최대 1M이고 M은 최대 100K다.


def main() -> None:

    # [Ideas]

    # 그냥 시뮬레이션 하면 되는거 아니야?
    # 합집합 연산을 한 다음에 뭐가 어디에 속해있는지를 기억해야 한다.

    # 유니온파인드가 뭐더라?
    # 각 집합의 루트를 찾아서 둘이 합친다.
    # 이걸 반복하면 관계를 만들 수 있음. 아 기억나네.

    # 이거 부모 노드 그래프 하나 만들고
    # 루트 찾는 함수 하나 만들면 되는거다.

    # 근데, 부모가 없으면 자기 자신을 가리키고 있도록 하는 편이 좋아보임.
    # 부모가 없다고 다 -1로 두면 그 둘을 구분하기 어렵다.

    # 대충 짰더니 시간초과가 난다. 트리가 깊어지지 않게 관리를 좀 해주자.
    # 부모를 최대한 루트에 가깝게 설정해야 한다.
    # 그러니까, find_root가 최대한 탐색을 적게 하도록 해야한다는 거지.

    ##########

    sys.setrecursionlimit(10**6)

    N, M = map(int, input().split())

    parents = [i for i in range(N + 1)]

    def find_root(node):
        # 부모가 자신이다 = 루트도달
        if node == parents[node]:
            return node

        # 부모가 있으면 계속 올라간다. 올라가기 전 루트로 부모 변경.
        parents[node] = find_root(parents[node])
        return parents[node]

    for _ in range(M):
        c, a, b = map(int, input().split())

        # 둘 다 루트를 미리 찾아 놓아도 된다.
        a = find_root(a)
        b = find_root(b)

        # 0이면 합치기
        if c == 0:
            if a == b:
                continue
            parents[a] = b

        # 1이면 포함검사, 루트가 같으면 포함됨
        elif c == 1:
            if a == b:
                print("YES")
            else:
                print("NO")

    ##########

    return


# [Review]

# union-find 알고리즘을 너무 오랜만에 보네.
# 완전 정석적인 문제다.

# 아직 재활 중이라 그런지 setrecursionlimit을 까먹었다.
# 이거 재귀깊이가 꽤 깊은데 말이지.

# 그리고 100만이라는 수치를 너무 무시했다.
# 최적화는 중대사항이긴 하지.


if __name__ == "__main__":
    main()
