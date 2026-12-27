# Authored by : marigold2003
# Date : 2026-12-27
# Link : https://www.acmicpc.net/problem/9250


import sys

input = sys.stdin.readline


# [Summary] 문자열 집합 판별

# 집합 S는 크기가 N이고, 원소가 문자열인 집합이다.

# Q개의 문자열이 주어졌을 때,
# 각 문자열의 부분 문자열이 집합 S에 있는지 판별하는 프로그램을 작성하시오.

# N ≤ 1000, 집합의 문자열의 길이는 100을 넘지 않는다.
# Q ≤ 1000, 문자열의 길이는 10000을 넘지 않는다.


def main() -> None:

    # [Ideas]

    # N개의 단어를 Q개의 문자열에 대해 다 비교할 수 있을까?
    # 판정만 백만번. 근데 판정도 kmp를 써도 문자열 길이만큼은 쓴다.
    # 이건 절대 아니라고 할 수 있겠다.

    # 집합 S는 변하지 않는다는 점을 이용해야 할 것 같은데.
    # 지금까지 해 온 걸 생각하면 이번에도 트라이를 쓰긴 할 것 같다.

    # 하지만 어떻게? 일단 집합 S를 전부 담은 트라이를 만들고.
    # Q개의 문자열을 시작마다 전부 트라이에 넣어본다면?
    # 이 경우 최악이 10**7 인거같은데 될랑말랑. 아니지 집합문자열까지 하면 10**9.

    # 그렇다면 더 줄여야한다.
    # 일단 10**5는 들고 간다. 트라이 + Q.
    # 그러면 여유가 거의 없어서 무조건 문자열은 한번에 처리가 되어야하는데.
    # 이건 마치 kmp의 실패함수를 써야 한다고 말하는 것 같지 않은가?

    # 그게 바로 아호-코라식이구나.
    # https://pangtrue.tistory.com/305

    ##########

    from collections import deque

    class TrieNode:
        def __init__(self):
            self.children = [None] * 26
            self.isEnd = False
            self.fail = None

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

            node.isEnd = True

        def makeTable(self) -> None:
            queue = deque()
            self.root.fail = self.root

            for child in self.root.children:
                if not child:
                    continue
                child.fail = self.root
                queue.append(child)

            while queue:
                curr = queue.popleft()

                for idx in range(26):
                    nxt = curr.children[idx]
                    if not nxt:
                        continue

                    dest = curr.fail
                    while dest != self.root and not dest.children[idx]:
                        dest = dest.fail

                    if dest.children[idx]:
                        nxt.fail = dest.children[idx]
                    else:
                        nxt.fail = self.root

                    if nxt.fail.isEnd:
                        nxt.isEnd = True

                    queue.append(nxt)

        def check(self, string) -> bool:
            node = self.root

            for ch in string:
                idx = ord(ch) - ord("a")

                while node != self.root and not node.children[idx]:
                    node = node.fail

                if node.children[idx]:
                    node = node.children[idx]

                if node.isEnd:
                    return True

            return False

    N = int(input())
    nTrie = Trie()
    for _ in range(N):
        nTrie.insert(input().rstrip())

    nTrie.makeTable()

    Q = int(input())
    for _ in range(Q):
        if nTrie.check(input().rstrip()):
            print("YES")
        else:
            print("NO")

    ##########

    return


# [Review]

# 최백준 선생님은 다 계획이 있으시구나?
# KMP 문제 다음에 트라이를 배치한 후
# 아호-코라식 문제를 던져줘버리네.


if __name__ == "__main__":
    main()
