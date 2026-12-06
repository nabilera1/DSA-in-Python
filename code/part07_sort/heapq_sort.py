"""
[프로그램 7-5] 파이썬 heapq 모듈을 이용한 정렬

- heapify 로 최소 힙을 만든 뒤 heappop 을 N 번 하면 오름차순으로 꺼내진다. O(N log N)
- 상위 K 개만 필요하면 heapq.nsmallest(k, data), heapq.nlargest(k, data) 가 편리하다.
- 원본 코드는 원래 리스트를 비우면서 정렬한다는 점에 주의(heappop 이 원소를 제거함).
  여기서는 원본을 보존하기 위해 복사본을 사용하였다.
"""
import heapq


def heapq_sort(values: list) -> list:
    heap = list(values)          # 원본 보존을 위해 복사
    heapq.heapify(heap)
    return [heapq.heappop(heap) for _ in range(len(heap))]


if __name__ == "__main__":
    data = [54, 88, 77, 26, 93, 17, 49, 10, 17, 77, 11, 31, 22, 44, 17, 20]
    print('정렬 전:\t', data)
    heap_view = list(data)
    heapq.heapify(heap_view)
    print('힙:\t\t', heap_view)
    print('정렬 후:\t', heapq_sort(data))
    print('가장 작은 3개:', heapq.nsmallest(3, data))
