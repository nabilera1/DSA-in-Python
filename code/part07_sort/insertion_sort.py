"""
[프로그램 7-2] 삽입 정렬 (Insertion Sort)

방법: 왼쪽은 이미 정렬된 부분이라고 보고, 새 원소를 왼쪽으로 옮기며 알맞은 자리에 '삽입'한다.
      카드 게임에서 손에 든 카드를 정리하는 방법과 같다.

- 최선(이미 정렬됨): O(N)  - 각 원소가 한 번 비교하고 멈춘다
- 평균/최악(역순):   O(N^2)
- 안정 정렬, 제자리 정렬
- 거의 정렬된 데이터와 작은 데이터에 매우 빠르다. 그래서 파이썬의 sort(Timsort/Powersort)도
  짧은 구간은 삽입 정렬(정확히는 이진 삽입 정렬)로 처리한다.

원본 코드의 문제점과 수정 내용
- 원본은 안쪽 반복에서 '교환할 필요가 없을 때 멈추는(break)' 부분이 없다.
  그래서 이미 정렬된 입력에서도 끝까지 비교하여 최선의 경우가 O(N) 이 아니라 O(N^2) 이 된다.
  결과는 맞지만 삽입 정렬의 가장 중요한 장점이 사라지므로 break 를 추가하였다.
"""


def insertion_sort(values: list) -> list:
    for current in range(1, len(values)):
        position = current
        while position > 0 and values[position - 1] > values[position]:
            values[position - 1], values[position] = values[position], values[position - 1]
            position -= 1               # 왼쪽 원소가 더 크면 계속 왼쪽으로, 아니면 멈춘다
    return values


def insertion_sort_shift(values: list) -> list:
    """교환 대신 '밀어내기'로 구현한 버전. 대입 횟수가 약 1/3 로 줄어든다."""
    for current in range(1, len(values)):
        item = values[current]
        position = current
        while position > 0 and values[position - 1] > item:
            values[position] = values[position - 1]     # 큰 값을 오른쪽으로 한 칸 민다
            position -= 1
        values[position] = item
    return values


if __name__ == "__main__":
    data = [54, 88, 77, 26, 93, 17, 49, 10, 17, 77, 11, 31, 22, 44, 17, 20]
    print('정렬 전:\t', data)
    insertion_sort(data)
    print('정렬 후:\t', data)
