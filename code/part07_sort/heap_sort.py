"""
[프로그램 7-4] 힙 정렬 (Heap Sort, 1964, J. W. J. Williams)

방법
1) 리스트를 '최대 힙'으로 만든다.                       O(N)
2) 루트(최댓값)를 맨 뒤 원소와 교환하고, 힙 크기를 1 줄인 뒤
   루트에서 downheap 하여 힙을 복구한다. 이를 N-1 번 반복. O(N log N)

- 최선/평균/최악 모두 O(N log N), 추가 메모리 O(1), 불안정 정렬
- 리스트의 0번 칸은 쓰지 않는다(부모/자식 인덱스 계산을 간단히 하기 위해).

원본 코드의 문제점과 수정 내용
- 원본 downheap(i, size) 는 리스트를 매개변수로 받지 않고 전역 변수 a 를 사용했다.
  그래서 a 라는 이름이 아닌 리스트를 정렬하면 엉뚱한 리스트를 건드리거나 오류가 난다.
  -> 정렬할 리스트를 매개변수로 넘기도록 수정하였다.
"""


def downheap(heap: list, index: int, size: int):
    """최대 힙: heap[index] 를 더 큰 자식과 비교하며 내린다. heap[1..size] 만 힙으로 본다."""
    while 2 * index <= size:
        child = 2 * index
        if child < size and heap[child] < heap[child + 1]:
            child += 1                          # 더 큰 자식 선택
        if heap[index] >= heap[child]:
            break
        heap[index], heap[child] = heap[child], heap[index]
        index = child


def create_heap(heap: list):
    size = len(heap) - 1
    for index in range(size // 2, 0, -1):
        downheap(heap, index, size)


def heap_sort(heap: list) -> list:
    """heap[0] 은 사용하지 않는 자리. heap[1:] 을 오름차순으로 정렬한다."""
    create_heap(heap)
    last = len(heap) - 1
    while last > 1:
        heap[1], heap[last] = heap[last], heap[1]   # 최댓값을 맨 뒤로
        last -= 1
        downheap(heap, 1, last)
    return heap


if __name__ == "__main__":
    data = [None, 54, 88, 77, 26, 93, 17, 49, 10, 17, 77, 11, 31, 22, 44, 17, 20]
    print('정렬 전:\t', data[1:])
    create_heap(data)
    print('최대 힙:\t', data[1:])
    heap_sort(data)
    print('정렬 후:\t', data[1:])
