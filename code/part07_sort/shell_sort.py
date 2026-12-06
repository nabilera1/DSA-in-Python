"""
[프로그램 7-3] 쉘 정렬 (Shell Sort, 1959, Donald Shell)

방법: 간격(gap) h 만큼 떨어진 원소끼리 삽입 정렬(h-정렬)을 하고, h 를 줄여 가며 반복한다.
      마지막에 h = 1 로 일반 삽입 정렬을 하지만, 이미 거의 정렬되어 있어 빠르다.

간격 수열에 따라 성능이 달라진다.
- Knuth 수열 3h+1 : 1, 4, 13, 40, 121, ...  -> 최악 O(N^1.5)
- 정확한 평균 시간 복잡도는 아직 밝혀지지 않았다(열린 문제).

원본 코드와 달라진 점
- 원본은 h = 4 에서 시작해 4, 1 두 간격만 사용했다(주석에 명시됨).
  데이터가 커지면 이 방식은 사실상 삽입 정렬과 비슷해진다. 그래서 N 에 맞춰
  알맞은 3h+1 간격부터 시작하도록 바꾸었다. (데이터 16개이면 13, 4, 1 간격을 차례로 사용)
"""


def shell_sort(values: list) -> list:
    size = len(values)
    gap = 1
    while gap < size // 3:          # N 보다 작은 가장 큰 3h+1 간격 찾기
        gap = 3 * gap + 1
    while gap >= 1:
        for current in range(gap, size):           # gap-정렬 (간격이 gap 인 삽입 정렬)
            position = current
            while position >= gap and values[position] < values[position - gap]:
                values[position], values[position - gap] = values[position - gap], values[position]
                position -= gap
        gap //= 3
    return values


if __name__ == "__main__":
    data = [54, 88, 77, 26, 93, 17, 49, 10, 17, 77, 11, 31, 22, 44, 17, 20]
    print('정렬 전:\t', data)
    shell_sort(data)
    print('정렬 후:\t', data)
