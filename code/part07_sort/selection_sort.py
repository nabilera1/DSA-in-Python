"""
[프로그램 7-1] 선택 정렬 (Selection Sort)

방법: 아직 정렬되지 않은 부분에서 최솟값을 '선택'해 그 부분의 맨 앞과 교환한다.

  pass 0: [54 88 77 26 93 17 ...] 에서 최솟값 10 을 찾아 0번 자리와 교환
  pass 1: 1번 이후에서 최솟값을 찾아 1번 자리와 교환 ...

- 비교 횟수: 항상 N(N-1)/2  -> 최선/평균/최악 모두 O(N^2)
- 교환 횟수: 최대 N-1 번 (교환 비용이 큰 데이터에 유리)
- 불안정 정렬: 같은 값의 상대적 순서가 바뀔 수 있다. 예) [5a, 5b, 2] -> [2, 5b, 5a]

원본 코드와 달라진 점
- 안쪽 반복을 i 가 아니라 i+1 부터 시작해 자기 자신과의 불필요한 비교를 없앴다. (결과는 같다)
"""


def selection_sort(values: list) -> list:
    size = len(values)
    for front in range(size - 1):
        min_index = front
        for scan in range(front + 1, size):
            if values[scan] < values[min_index]:
                min_index = scan
        values[front], values[min_index] = values[min_index], values[front]
    return values


if __name__ == "__main__":
    data = [54, 88, 77, 26, 93, 17, 49, 10, 17, 77, 11, 31, 22, 44, 17, 20]
    print('정렬 전:\t', data)
    selection_sort(data)
    print('정렬 후:\t', data)
