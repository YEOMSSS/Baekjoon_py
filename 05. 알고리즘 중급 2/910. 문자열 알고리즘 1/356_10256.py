# Authored by : marigold2003
# Date : 2026-12-28
# Link : https://www.acmicpc.net/problem/10256


import sys

input = sys.stdin.readline


# [Summary] 돌연변이

# 문자열과 마커가 주어진다.
# 마커는 아무 부분이나 하나 잡아서 뒤집을 수 있다. 그것도 마커로 정의한다.
# 문자열에 마커가 몇 번이나 출현하는지 출력하시오.


def main() -> None:

    # [Ideas]

    # 일단 마커 집합을 만든다. 마커는 100 이하 길이니까 가능.
    # 그걸로 트라이를 뽑는다. 그걸로 kmp를 굴린다.
    # 또 아호 코라식이구나.

    ##########

    from collections import deque

    class TrieNode:
        def __init__(self):
            self.children = [None] * 4
            self.endCnt = 0
            self.fail = None

    class Trie:
        def __init__(self):
            self.root = TrieNode()

        def insert(self, string) -> None:
            node = self.root

            for ch in string:
                idx = "ACGT".index(ch)
                if not node.children[idx]:
                    node.children[idx] = TrieNode()
                node = node.children[idx]

            node.endCnt += 1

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

                for idx in range(4):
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

                    if nxt.fail.endCnt:
                        nxt.endCnt += nxt.fail.endCnt

                    queue.append(nxt)

        def check(self, string) -> int:
            node = self.root
            cnt = 0

            for ch in string:
                idx = "ACGT".index(ch)

                while node != self.root and not node.children[idx]:
                    node = node.fail

                if node.children[idx]:
                    node = node.children[idx]

                if node.endCnt:
                    cnt += node.endCnt

            return cnt

    T = int(input())

    for _ in range(T):
        N, M = map(int, input().split())
        nString = input().rstrip()
        mString = input().rstrip()

        mTrie = Trie()
        mSet = set()

        mSet.add(mString)
        # 뒤집을 길이
        for i in range(2, M + 1):
            # 뒤집기가 끝나는 인덱스
            for j in range(i, M + 1):
                start = mString[: j - i]
                mid = mString[j - i : j][::-1]
                end = mString[j:]
                mSet.add(start + mid + end)

        for m in mSet:
            mTrie.insert(m)

        mTrie.makeTable()

        print(mTrie.check(nString))

    ##########

    return


# [Review]

# 아호코라식 응용.
# 코드를 짤 줄 알면 베스트.

# 너무 빡세다?
# 그럼 각 줄이 뭘 뜻하는지 해석이라도 할줄알아야지.
# 그래야 그때그때 뜯으면서 문제에 맞춰 수정할 거 아니냐.


if __name__ == "__main__":
    main()
