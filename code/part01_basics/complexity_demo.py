"""
[보충 학습] 시간 복잡도 체감 실험 - 강의 PPT 1.2~1.3절 보충

같은 문제(정렬된 리스트에서 값 찾기)를 O(N) 과 O(log N) 방법으로 풀어
입력 크기가 커질 때 '비교 횟수'가 어떻게 늘어나는지 비교한다.

대회에서 쓰는 어림 계산 (파이썬 기준, 1초 제한)
- 파이썬은 단순 연산을 1초에 대략 10^7 회 안팎 처리한다고 보고 알고리즘을 고른다.
  N = 10^5 이면 O(N^2) = 10^10 은 불가능, O(N log N) 은 약 1.7 * 10^6 으로 가능.
"""
import math


def linear_search_count(sorted_values: list, target: int) -> int:
    """앞에서부터 하나씩 비교. 비교 횟수를 반환한다."""
    comparisons = 0
    for value in sorted_values:
        comparisons += 1
        if value == target:
            break
    return comparisons


def binary_search_count(sorted_values: list, target: int) -> int:
    """가운데와 비교해 탐색 범위를 절반씩 줄인다. 비교 횟수를 반환한다."""
    comparisons = 0
    low, high = 0, len(sorted_values) - 1
    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        if sorted_values[mid] == target:
            break
        if sorted_values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return comparisons


if __name__ == "__main__":
    print(f"{'N':>10} {'순차탐색':>10} {'이진탐색':>10} {'log2(N)':>10}")
    for size in [10, 100, 1_000, 10_000, 100_000, 1_000_000]:
        values = list(range(size))
        target = size - 1                      # 최악의 경우: 마지막 원소 찾기
        print(f"{size:>10} {linear_search_count(values, target):>10} "
              f"{binary_search_count(values, target):>10} {math.log2(size):>10.1f}")
