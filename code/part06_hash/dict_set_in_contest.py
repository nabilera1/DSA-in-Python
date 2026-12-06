"""
[보충 학습 / 대회 필수] 파이썬 dict, set 으로 해시 활용하기

- dict 와 set 은 해시 테이블로 구현되어 있어 삽입/탐색/삭제가 평균 O(1) 이다.
- 'x in 리스트' 는 O(N), 'x in 집합' 은 평균 O(1). 대회에서 시간 초과를 가르는 차이다.
- collections.Counter : 개수 세기,  collections.defaultdict : 기본값이 있는 dict

대표 문제: 백준 1764 듣보잡(교집합), 10816 숫자 카드 2(개수 세기),
          두 수의 합(Two Sum) - 코딩 테스트 1번 문제로 자주 나오는 유형
"""
from collections import Counter, defaultdict


def two_sum(numbers: list, target: int):
    """합이 target 인 두 원소의 인덱스 (i < j) 를 반환. 없으면 None. O(N)"""
    seen = {}                                   # 값 -> 인덱스
    for index, value in enumerate(numbers):
        need = target - value
        if need in seen:                        # 평균 O(1) 탐색
            return (seen[need], index)
        seen[value] = index
    return None


def common_names(heard: list, seen: list) -> list:
    """두 명단에 모두 있는 이름을 사전순으로 (백준 1764 유형)"""
    return sorted(set(heard) & set(seen))


def group_anagrams(words: list) -> list:
    """철자 구성이 같은 단어끼리 묶는다. 정렬한 문자열을 키로 쓴다."""
    groups = defaultdict(list)
    for word in words:
        groups[''.join(sorted(word))].append(word)
    return list(groups.values())


if __name__ == "__main__":
    print(two_sum([2, 7, 11, 15], 9))                       # (0, 1)
    print(common_names(['ohhenrie', 'charlie', 'baesangwook'],
                       ['obama', 'baesangwook', 'ohhenrie', 'clinton']))
    print(Counter([6, 3, 2, 10, 10, 10, -10, -10, 7, 3])[10])   # 3
    print(group_anagrams(['eat', 'tea', 'tan', 'ate', 'nat', 'bat']))
