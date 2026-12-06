"""
[프로그램 4-3, 4-4] 이진 힙 (Binary Heap) - 최소 힙

힙 속성: 모든 노드의 키는 자식의 키보다 작거나 같다. -> 루트가 항상 최솟값.
완전 이진 트리이므로 리스트에 빈틈없이 저장한다. 계산을 쉽게 하려고 0번 칸은 비워 둔다.
    노드 i 의 왼쪽 자식 = 2i, 오른쪽 자식 = 2i+1, 부모 = i // 2

연산                    방법                                   시간
insert(삽입)            맨 끝에 넣고 부모와 비교하며 올라감(upheap)   O(log N)
delete_min(최솟값 삭제) 루트를 꺼내고 마지막 원소를 루트로 옮긴 뒤
                        작은 자식과 비교하며 내려감(downheap)        O(log N)
create_heap(힙 만들기)  N//2 번 노드부터 1번까지 downheap               O(N)  (O(N log N) 이 아님에 주의)

각 원소는 [키, 데이터] 형태이며 키(인덱스 0)를 기준으로 비교한다.

원본 코드와 달라진 점
- 변수명 a, N, k 를 heap, size, child 로 바꾸었다.
- downheap 의 비교를 '<=' 로 바꾸어 키가 같을 때 불필요한 교환을 하지 않게 하였다.
- 원본 주석 'downheap: 힙을 올라가며' 는 '내려가며'의 오타라서 바로잡았다.
"""


class BHeap:
    def __init__(self, items=None):
        # heap[0] 은 사용하지 않는 자리(None)
        self.heap = [None] + (list(items) if items else [])
        self.size = len(self.heap) - 1

    def create_heap(self):
        """리스트 전체를 힙으로 만든다. 자식이 있는 마지막 노드(size//2)부터 거꾸로 downheap."""
        for index in range(self.size // 2, 0, -1):
            self.downheap(index)

    def insert(self, entry):
        self.heap.append(entry)
        self.size += 1
        self.upheap(self.size)

    def delete_min(self):
        if self.size == 0:
            raise IndexError('힙이 비어 있음')
        minimum = self.heap[1]
        self.heap[1] = self.heap[self.size]    # 마지막 원소를 루트로
        self.heap.pop()
        self.size -= 1
        if self.size > 0:
            self.downheap(1)
        return minimum

    def downheap(self, index):
        """index 의 원소를 자식과 비교하며 제자리를 찾을 때까지 내린다."""
        while 2 * index <= self.size:              # 왼쪽 자식이 있는 동안
            child = 2 * index                      # 왼쪽 자식
            if child < self.size and self.heap[child + 1][0] < self.heap[child][0]:
                child += 1                         # 오른쪽 자식이 더 작으면 오른쪽 선택
            if self.heap[index][0] <= self.heap[child][0]:
                break                              # 자식보다 작거나 같으면 제자리
            self.heap[index], self.heap[child] = self.heap[child], self.heap[index]
            index = child

    def upheap(self, index):
        """index 의 원소를 부모와 비교하며 올린다."""
        while index > 1 and self.heap[index // 2][0] > self.heap[index][0]:
            parent = index // 2
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            index = parent

    def keys(self) -> list:
        return [entry[0] for entry in self.heap[1:]]

    def print_heap(self):
        print(''.join('[%2d %s]' % (key, value) for key, value in self.heap[1:]))
        print('힙 크기 =', self.size)


if __name__ == "__main__":
    fruits = [[90, 'watermelon'], [80, 'pear'], [70, 'melon'], [50, 'lime'],
              [60, 'mango'], [20, 'cherry'], [30, 'grape'], [35, 'orange'],
              [10, 'apricot'], [15, 'banana'], [45, 'lemon'], [40, 'kiwi']]
    heap = BHeap(fruits)
    print('힙 만들기 전:\t', end='')
    heap.print_heap()
    heap.create_heap()
    print('최소 힙:\t', end='')
    heap.print_heap()
    print('최솟값 삭제:', heap.delete_min())
    heap.print_heap()
    heap.insert([5, 'apple'])
    print('5 삽입 후:')
    heap.print_heap()
