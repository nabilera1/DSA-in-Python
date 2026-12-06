"""
[프로그램 7-7] 퀵 정렬 (Quick Sort, 1959, Tony Hoare)

분할 정복
1) 피벗(pivot)을 하나 고른다. (여기서는 맨 앞 원소)
2) 분할(partition): 피벗보다 작은 것은 왼쪽, 큰 것은 오른쪽으로 모은다.
3) 왼쪽 부분과 오른쪽 부분을 각각 순환적으로 정렬한다.

- 평균 O(N log N), 최악 O(N^2) (이미 정렬된 입력에서 맨 앞을 피벗으로 고르면 최악)
- 최악을 피하는 방법: 무작위 피벗, 세 값의 중앙값(median-of-three) 피벗
- 불안정 정렬, 제자리 정렬
- 원소 값이 같은 것이 많으면 3-way 분할이 유리하다 (연습문제 7-43)

이 분할 방식(호어 방식의 변형)
- left 는 왼쪽에서 오른쪽으로, 피벗보다 크거나 같은 원소에서 멈춘다.
- right 는 오른쪽에서 왼쪽으로, 피벗보다 작거나 같은 원소에서 멈춘다.
- 둘이 엇갈리기 전이면 교환하고 계속, 엇갈리면 피벗을 right 자리와 교환한다.
- '같은 값에서도 멈추는' 덕분에 같은 값이 많아도 양쪽이 고르게 나뉜다.
"""
import random


def partition(values: list, pivot: int, high: int) -> int:
    left, right = pivot + 1, high
    while True:
        while left < high and values[left] < values[pivot]:
            left += 1
        while right > pivot and values[right] > values[pivot]:
            right -= 1
        if right <= left:
            break
        values[left], values[right] = values[right], values[left]
        left += 1
        right -= 1
    values[pivot], values[right] = values[right], values[pivot]
    return right                         # 피벗의 최종 위치


def quick_sort(values: list, low: int, high: int):
    if low < high:
        pivot_pos = partition(values, low, high)
        quick_sort(values, low, pivot_pos - 1)
        quick_sort(values, pivot_pos + 1, high)


def randomized_quick_sort(values: list, low: int, high: int):
    """무작위 원소를 맨 앞으로 옮겨 피벗으로 쓴다 -> 어떤 입력에도 기대 시간 O(N log N)"""
    if low < high:
        chosen = random.randint(low, high)
        values[low], values[chosen] = values[chosen], values[low]
        pivot_pos = partition(values, low, high)
        randomized_quick_sort(values, low, pivot_pos - 1)
        randomized_quick_sort(values, pivot_pos + 1, high)


if __name__ == "__main__":
    data = [54, 88, 77, 26, 93, 17, 49, 10, 17, 77, 11, 31, 22, 44, 17, 20]
    print('정렬 전:\t', data)
    quick_sort(data, 0, len(data) - 1)
    print('정렬 후:\t', data)
