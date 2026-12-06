"""
[보충 학습 / 대회 필수] heapq 모듈로 우선순위 큐 사용하기

- heapq 는 '최소 힙'을 리스트 위에서 관리하는 함수 모음이다. (0번 칸부터 사용)
    heapq.heappush(heap, item)  O(log N)
    heapq.heappop(heap)         O(log N), 가장 작은 원소를 꺼냄
    heapq.heapify(list)         O(N)
- 최대 힙이 필요하면 값에 -1 을 곱해서 넣고, 꺼낼 때 다시 -1 을 곱한다.
- (우선순위, 데이터) 튜플을 넣으면 우선순위 기준으로 정렬된다.

대표 문제: 백준 1927 최소 힙, 11279 최대 힙, 1715 카드 정렬하기, 1655 가운데를 말해요
"""
import heapq


def merge_cost(card_piles: list) -> int:
    """카드 묶음을 두 개씩 합칠 때 비교 횟수의 최솟값 (백준 1715 유형).
    항상 가장 작은 두 묶음을 먼저 합치는 것이 최적이다(허프만 코드와 같은 원리)."""
    heap = list(card_piles)
    heapq.heapify(heap)
    total = 0
    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        total += first + second
        heapq.heappush(heap, first + second)
    return total


def running_median(stream: list) -> list:
    """수를 하나씩 받을 때마다 지금까지의 중앙값(짝수 개면 작은 쪽)을 구한다 (백준 1655 유형).
    왼쪽 절반은 최대 힙(음수 저장), 오른쪽 절반은 최소 힙으로 관리한다."""
    lower, upper = [], []      # lower: 최대 힙(부호 반전), upper: 최소 힙
    medians = []
    for value in stream:
        if len(lower) == len(upper):
            heapq.heappush(lower, -value)
        else:
            heapq.heappush(upper, value)
        if upper and -lower[0] > upper[0]:            # 왼쪽 최댓값이 오른쪽 최솟값보다 크면 교환
            left_top = -heapq.heappop(lower)
            right_top = heapq.heappop(upper)
            heapq.heappush(lower, -right_top)
            heapq.heappush(upper, left_top)
        medians.append(-lower[0])
    return medians


if __name__ == "__main__":
    tasks = []
    heapq.heappush(tasks, (3, '숙제'))
    heapq.heappush(tasks, (1, '시험 공부'))
    heapq.heappush(tasks, (2, '동아리'))
    while tasks:
        print(heapq.heappop(tasks))          # 우선순위 1, 2, 3 순서로 나온다

    print(merge_cost([10, 20, 40]))           # 100
    print(running_median([1, 5, 2, 10, -99, 7, 5]))   # [1, 1, 2, 2, 2, 2, 5]
