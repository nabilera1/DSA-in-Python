"""
[프로그램 7-6] 합병 정렬 (Merge Sort, 1945, John von Neumann)

분할 정복(Divide and Conquer)
1) 분할: 리스트를 반으로 나눈다.
2) 정복: 각 절반을 순환적으로 정렬한다.
3) 합병: 정렬된 두 절반을 하나로 합친다. (두 줄의 맨 앞끼리 비교해 작은 것을 꺼냄)

- 항상 O(N log N): 높이 log N 의 분할 트리에서 각 층마다 합병에 O(N)
- 안정 정렬 (같은 값이면 왼쪽 것을 먼저 꺼내기 때문: 아래 '<=' 가 그 역할)
- 보조 리스트가 필요하다: 추가 메모리 O(N)
- 응용: 역순쌍(inversion) 개수 세기 - 대회 단골 (백준 1517 버블 소트)
"""


def merge(values: list, buffer: list, low: int, mid: int, high: int):
    left, right = low, mid + 1
    for slot in range(low, high + 1):
        if left > mid:                              # 왼쪽이 먼저 소진
            buffer[slot] = values[right]
            right += 1
        elif right > high:                          # 오른쪽이 먼저 소진
            buffer[slot] = values[left]
            left += 1
        elif values[left] <= values[right]:         # 같으면 왼쪽 먼저 -> 안정 정렬
            buffer[slot] = values[left]
            left += 1
        else:
            buffer[slot] = values[right]
            right += 1
    for slot in range(low, high + 1):
        values[slot] = buffer[slot]


def merge_sort(values: list, buffer: list, low: int, high: int):
    if high <= low:
        return
    mid = low + (high - low) // 2
    merge_sort(values, buffer, low, mid)
    merge_sort(values, buffer, mid + 1, high)
    merge(values, buffer, low, mid, high)


def sort(values: list) -> list:
    """편하게 쓰기 위한 감싸기 함수"""
    merge_sort(values, [None] * len(values), 0, len(values) - 1)
    return values


def count_inversions(values: list) -> int:
    """i < j 이면서 values[i] > values[j] 인 쌍의 수. 합병 과정에서 함께 센다. O(N log N)"""
    if len(values) <= 1:
        return 0
    mid = len(values) // 2
    left_part, right_part = values[:mid], values[mid:]
    total = count_inversions(left_part) + count_inversions(right_part)
    left = right = slot = 0
    while left < len(left_part) and right < len(right_part):
        if left_part[left] <= right_part[right]:
            values[slot] = left_part[left]
            left += 1
        else:
            values[slot] = right_part[right]
            right += 1
            total += len(left_part) - left        # 왼쪽에 남은 원소들이 모두 더 크다
        slot += 1
    for item in left_part[left:] + right_part[right:]:
        values[slot] = item
        slot += 1
    return total


if __name__ == "__main__":
    data = [54, 88, 77, 26, 93, 17, 49, 10, 17, 77, 11, 31, 22, 44, 17, 20]
    print('정렬 전:\t', data)
    print('정렬 후:\t', sort(data))
    print('역순쌍 개수:', count_inversions([3, 1, 2]))     # 2
