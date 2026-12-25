# Authored by : marigold2003
# Date : 2026-12-25
# Link : https://www.acmicpc.net/problem/1701


import sys

input = sys.stdin.readline


# [Summary] Cubeditor

# 첫째 줄에 문자열이 주어진다.
# 문자열의 길이는 최대 5,000이고, 문자열은 모두 소문자로만 이루어져 있다.
# 입력에서 주어진 문자열의 두 번이상 나오는 부분문자열 중에서 가장 긴 길이를 출력한다.


def main() -> None:

    # [Ideas]

    # kmp 실패함수찾기를 모든 인덱스에 시작해주면 된다.
    # 그리고 모든 경우에서 가장 긴 걸 찾으면 될 듯?
    # kmp를 돌리면 시작인덱스부터 현재까지의 제일 긴 단어가 나오니까.

    # 근데 이게 시간제한이 통과가 되나? 시간복잡도 대충 보자.
    # O(N)으로 돌아가지않나? 그걸 N번이니까 N제곱...
    # 5000**2 = 25 000 000 흠. 단순연산이면 가능할거같기도 하고.

    # kmp문제고 골드 2인건 말이 안되니까, 분명 다른 방법이 있을 것이다.
    # 결국 N제곱 시간복잡도라면 브루트포스와 동일할 수 있을듯.

    # 부분문자열을 찾는 문제인거니까, 같은 데이터가 두 개 있다고 생각해보자.
    # 위아래에 딱 맞춰서 놓으면, 둘은 완전히 겹친다.
    # 밑에있는 데이터를 한칸 오른쪽으로 밀어볼까?
    # 여기서 위에있는거랑 쭉 비교하면서 겹치는 가장 긴 걸 보자는 것이다.
    # 그러면 그게 겹치는 부분문자열이 되겠지?
    # 이걸 끝까지 한칸씩 밀면서 반복하면 되는 것이다.

    # dabcabc를 두개 만드는거지.
    #    dabcabc에서 abc가 위아래로 딱 겹치니까 저게 답이 되는것이다.
    # 쉽지 않네 진짜

    ##########

    # def makeTable(target):
    #     patternSize = len(target)
    #     table = [0] * patternSize
    #     j = 0
    #     for i in range(1, patternSize):
    #         # 현재 앞부분이 틀렸으니, 그보다 작은 앞부분 후보로 간다.
    #         while j > 0 and target[i] != target[j]:
    #             j = table[j - 1]
    #         # j와 i가 같으면 그냥 연장된다.
    #         if target[i] == target[j]:
    #             table[i] = j + 1
    #             j += 1
    #     return table

    # data = input().rstrip()

    # result = 0
    # for i in range(len(data)):
    #     result = max(result, max(makeTable(data[i:])))

    # print(result)

    ##########

    data = input().rstrip()
    N = len(data)

    result = 0
    # 0부터 시작하면 부분문자열이 아닌 데이터 전체가 반환됨.
    for i in range(1, N):
        if N - i <= result:
            break

        cnt = 0
        for j in range(N - i):
            if data[i + j] == data[j]:
                cnt += 1
                result = max(cnt, result)
            else:
                cnt = 0

    print(result)

    ##########

    return


# [Review]

# kmp도 은근히 응용이 많구나?
# 근데 이게 꼭 kmp를 써야 하는 문제인 걸까?
# 브루트포스로 풀 수 있네, 근데 이게 쉽지 않긴 하다. 워...


if __name__ == "__main__":
    main()
