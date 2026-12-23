# Authored by : marigold2003
# Date : 2026-12-22
# Link : https://www.acmicpc.net/problem/1786


import sys

input = sys.stdin.readline


# [Summary] 찾기

# O(nm)이 아닌 O(n)으로 T에 P가 몇 번 등장하는지 알 수 있는 알고리즘이 있다.
# T가 주어질 때 P가 몇 번 등장하는지 구하시오.

# https://10000cow.tistory.com/entry/%EB%AC%B8%EC%9E%90%EC%97%B4-%EA%B2%80%EC%83%89-%ED%95%9C-%EC%82%B4%EB%8F%84-%EC%9D%B4%ED%95%B4%ED%95%98%EB%8A%94-KMP-%EC%95%8C%EA%B3%A0%EB%A6%AC%EC%A6%98
# 한 살도 이해하는 KMP 알고리즘.


def main() -> None:

    # [Ideas]

    # KMP 알고리즘이 뭐지?

    # 일단 이걸 O(n)으로 해결해야 하니까, 문자열은 한번밖에 못 훑는다.
    # 그럼 단어 하나하나 target이랑 맞춰보면서 가야한다.
    # 본 걸 건너뛰어야 한다는 것이지.

    # 일단 기본적으로는, 모든 인덱스에서 시작해보는거지.
    # 그러다가 target이랑 다른 순간 다음으로 넘어가는것.

    # 한번 생각해보자. 하나씩 매칭하면서 보다가 한 다섯개 맞추고 여섯번째가 틀렸어.
    # 그럼 다섯번째까지는 어디서 시작해도 안될거라는 말 아닐까?
    # abcdegg에서 abcdef를 찾아야된다고 해보자.
    # e까지 맞고 첫 g에서 틀리잖아, 아예 두번째 g에서부터 봐도 되나?
    # 근데 abcdabc에서 abcdae를 찾는거라면?
    # abcda까지 맞는다. 근데 그 다음 b부터 시작할수가 없음.
    # 왜냐고? 끝에있는 a부터 똑같을 수도 있잖아.

    # 아, 알았다. 이제 저 b부터 볼때 target에 있는 b부터 보면 되네?
    # 이게 kmp구나?

    # target에서 각 인덱스마다 앞뒤가 얼마나 같게되는지 써둬야겠음.
    # 그만큼 data에서 앞으로 가서 다시 거기부터 또 읽어야되니까.
    # 이거는 dp를 이용할 수 있을 것 같은데.
    # 내 이전 칸까지의 앞뒤같은길이를 기억해두고,
    # 그만큼을 시작부터 이동해서 그거랑 내 칸이랑 같은지 보면 되겠네.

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

    def KMP(data, target):
        table = makeTable(target)
        dLen = len(data)
        tLen = len(target)

        dP = 0
        tP = 0
        count = 0
        locs = []
        for dP in range(0, dLen):
            while tP > 0 and data[dP] != target[tP]:
                tP = table[tP - 1]
            if data[dP] == target[tP]:
                if tP == tLen - 1:
                    count += 1
                    locs.append(dP - tLen + 1 + 1)
                    tP = table[tP]
                else:
                    tP += 1
        return count, locs

    data = input().rstrip()
    target = input().rstrip()

    cnt, locs = KMP(data, target)
    print(cnt)
    print(*locs)

    ##########

    return


# [Review]

# 아 힘들다진짜
# 새로운 알고리즘을 배운다는건 정말...
# 그래도 이해해야지, 이해해야 한다.


if __name__ == "__main__":
    main()
