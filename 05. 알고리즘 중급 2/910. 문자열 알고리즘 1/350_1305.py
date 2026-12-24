# Authored by : marigold2003
# Date : 2026-12-24
# Link : https://www.acmicpc.net/problem/1305


import sys

input = sys.stdin.readline


# [Summary] 제목

# 첫째 줄에 광고판의 크기 L이 주어지고,
# 둘째 줄에 현재 광고판에 보이는 문자열이 주어진다.
# 첫째 줄에 가능한 광고의 길이중 가장 짧은 것의 길이를 출력한다.


def main() -> None:

    # [Ideas]

    # kmp를 안해보고 왔다면 너무 어려웠을거같네.
    # 접두사와 접미사를 찾는다는 생각으로 일단 가보자.

    # 가장 짧은 반복을 찾는게 포인트인거 같은데.
    # kmp는 그냥 찾는거잖아.
    # baaabaabaaba 이런게 오면 aaabaabaab가 선택되는건가?
    # target의 길이를 미리 정해야 하는가?

    # kmp의 원리를 다시 한번 생각해보자.
    # 정해진 타겟을 데이터에 대고 한칸씩 밀어본다는 마인드였지.
    # 아, 이게 앞부분이 잘렸다고 생각할 필요가 없네.
    # 제일 짧은 길이는 항상 전광판의 첫번째 단어부터 시작이다.
    # 그럼 그냥 접두사접미사 찾는거만 그대로 가져오면 끝나는거네?
    # 그리고 제일 마지막부분에서 얼마나 겹치는지 보고 그걸 총길이에서 빼주면 끝.

    ##########

    def makeTable(target):
        patternSize = len(target)
        table = [0] * patternSize
        j = 0
        for i in range(1, patternSize):
            # 현재 앞부분이 틀렸으니, 그보다 작은 앞부분 후보로 간다.
            while j > 0 and target[i] != target[j]:
                j = table[j - 1]
            # j와 i가 같으면 그냥 연장된다.
            if target[i] == target[j]:
                table[i] = j + 1
                j += 1
        return table

    N = int(input())
    data = input().rstrip()
    print(N - makeTable(data)[-1])

    ##########

    return


# [Review]

# 1786번과 동일하지만, 동일하게 어렵다.
# 아니지, 오히려 문제 해석 때문에 더 어렵다고 봐도 무방.


if __name__ == "__main__":
    main()
