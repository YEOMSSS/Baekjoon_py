# Authored by : marigold2003
# Date : 2026-12-19
# Link : https://www.acmicpc.net/problem/12767


import sys

input = sys.stdin.readline


# [Summary] Ceiling Function

# 최대 20개의 숫자가 순서대로 들어와 이진 탐색 트리를 이룬다.
# 최대 50개의 숫자 배열이 입력될 때,
# 이진 탐색 트리 형태의 종류가 몇 개인지 출력하시오.


def main() -> None:

    # [Ideas]

    # 뭐, 문제를 해석하면 저렇게 된다는 거지.
    # 트리를 만들지 않고 저 형태를 구분할 수 있을까?

    # 노드에 일단 넣고, 작으면 왼쪽 크면 오른쪽이다.
    # 스택으로 이 트리를 구현할 수 있나?
    # 완전 편향된다고 할 때 한쪽으로 20개면 배열 칸이 2의 20승, 몇칸이냐 이거
    # 백만칸짜리 배열이 필요하다. 좀 그러네 이거는.

    # 그러면 인덱스만 따로 딕셔너리처럼 저장하면 되지 않나?
    # 키:밸류를 트리 인덱스:노드값으로 하는거지.
    # 그리고 그 딕셔너리에서 키만 keys로 뽑아서 set으로 묶어 구분하면 된다.
    # 오, 이거 괜찮은데?

    ##########

    N, M = map(int, input().split())

    shapes = set()

    for _ in range(N):
        data = list(map(int, input().split()))

        # bst 형태를 그린다.
        bst_dict = {1: data[0]}

        for d in data[1:]:
            # 노드는 항상 루트노드로 들어온다.
            idx = 1

            # idx가 리프를 넘어갈 때까지 좌우 자식으로 이동한다.
            while idx in bst_dict:
                val = bst_dict[idx]
                if d < val:
                    idx = idx << 1
                else:
                    idx = (idx << 1) + 1

            bst_dict[idx] = d

        # bst를 스택으로 했을 때 사용하는 인덱스 형태를 저장
        shapes.add(frozenset(bst_dict.keys()))

    print(len(shapes))

    ##########

    return


# [Review]

# 어라, 왜 이렇게 쉽게 풀리지? 뭐 틀렸나?
# 딱히 그런 건 아닌 것 같은데... 아이디어가 좀 쉽게 떠오른 느낌.
# 학부에서 균형이진트리를 스택으로 배운 걸 응용했다.

# frozenset에 대해서 배웠다. set계의 tuple.


if __name__ == "__main__":
    main()
