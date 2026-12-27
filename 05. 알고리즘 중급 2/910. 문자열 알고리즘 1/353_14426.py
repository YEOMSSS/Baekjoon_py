# Authored by : marigold2003
# Date : 2026-12-26
# Link : https://www.acmicpc.net/problem/14426


import sys

input = sys.stdin.readline


# [Summary] 접두사 찾기

# 총 N개의 문자열로 이루어진 집합 S가 주어진다.
# 입력으로 주어지는 M개의 문자열 중에서 집합 S에 포함되어 있는 문자열 중
# 적어도 하나의 접두사인 것의 개수를 구하는 프로그램을 작성하시오.


def main() -> None:

    # [Ideas]

    # 트라이를 써야 겠군.
    # 26칸짜리 노드를 리스트로 만들면 되려나?
    # 아니면 클래스로 노드를 만들어야 할까? 어떻게 했었지?
    # 노드를 만드는 걸로 가보자.

    ##########

    class TrieNode:
        def __init__(self):
            self.children = [None] * 26

    class Trie:
        def __init__(self):
            self.root = TrieNode()

        def insert(self, string) -> None:
            node = self.root

            for ch in string:
                idx = ord(ch) - ord("a")
                if not node.children[idx]:
                    node.children[idx] = TrieNode()
                node = node.children[idx]

        def check(self, string) -> bool:
            node = self.root

            for ch in string:
                idx = ord(ch) - ord("a")
                if not node.children[idx]:
                    return False
                node = node.children[idx]
            else:
                return True

    N, M = map(int, input().split())

    ntrie = Trie()
    for _ in range(N):
        ntrie.insert(input().rstrip())

    result = 0
    for _ in range(M):
        if ntrie.check(input().rstrip()):
            result += 1

    print(result)

    ##########

    return


# [Review]

# 예전에 리트코드에서 했던 트라이가 요기잉네.


if __name__ == "__main__":
    main()
