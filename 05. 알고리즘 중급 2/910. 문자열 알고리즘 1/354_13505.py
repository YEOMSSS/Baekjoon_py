# Authored by : marigold2003
# Date : 2026-12-26
# Link : https://www.acmicpc.net/problem/13505


import sys

input = sys.stdin.readline


# [Summary] 두 수 XOR

# N개의 수가 주어졌을 때,
# XOR한 값이 가장 큰 두 수를 찾는 프로그램을 작성하시오.

# N은 (2 ≤ N ≤ 100,000)이다.
# 입력으로 주어지는 수는 1,000,000,000보다 작거나 같은 음이 아닌 정수이다.


def main() -> None:

    # [Ideas]

    # 일단 xor을 전부 해보긴 해야하는거 아닌가?
    # 저러면 xor만 해도 몇이냐 이게, N제곱 시간복잡도니까 10**5 **2 10의 10승은 좀.

    # 너는 이진 트라이를 알고 있느냐?
    # 0 아니면 1로만 해가지고 노드를 만든다음에
    # 숫자를 일단 전부 집어넣는거지.

    # 그리고 그 트라이 안에 숫자를 하나씩 넣어서
    # 그 숫자가 포함되는 최대 xor값을 구해보는거다.
    # 무조건 1이 될 수 있는 방향의 자식으로 타고 내려가면 되겠네.
    # 그러면 자신과 반대되는 비트 쪽이 None이 아니어야 한다.

    ##########

    # class BTrieNode:
    #     def __init__(self):
    #         # 0 아니면 1이니까 두칸짜리 리스트로 충분함.
    #         self.children = [None] * 2

    class BTrie:
        def __init__(self, limit=30):
            self.root = [None] * 2
            self.limit = limit

        def insert(self, num):
            node = self.root
            # 최댓값을 찾는 게 목적인 트라이니까 상위비트부터 넣는다.
            for i in range(self.limit, -1, -1):
                bit = (num >> i) & 1
                if node[bit] is None:
                    node[bit] = [None] * 2
                node = node[bit]

        def getMaxXor(self, num):
            node = self.root
            biggest = 0

            for i in range(self.limit, -1, -1):
                # 상위비트부터 뽑아준다.
                bit = (num >> i) & 1

                if node[~bit] is not None:
                    # 반대 비트가 있으면 이 자릿수가 1이 된다.
                    biggest |= 1 << i
                    node = node[~bit]
                else:
                    # 없으면 같은 비트 쪽으로 이동
                    node = node[bit]

            return biggest

    N = int(input())
    nums = list(map(int, input().split()))
    # 10**9면 2**30으로 충분하다.
    ntrie = BTrie(limit=30)

    for n in nums:
        ntrie.insert(n)

    print(max(ntrie.getMaxXor(n) for n in nums))

    ##########

    return


# [Review]

# 트라이가 ㅈㄴ 재밌네
# 상병 이 진은 지금 뭐하고 살까?

if __name__ == "__main__":
    main()
