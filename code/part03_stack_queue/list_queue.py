"""
[프로그램 3-3] 파이썬 리스트로 구현한 큐 (Queue)

큐: 먼저 넣은 것을 먼저 꺼낸다. FIFO (First In, First Out)
- add(enqueue)    : 뒤(rear)에 넣기
- remove(dequeue) : 앞(front)에서 꺼내기

주의 (대회에서 시간 초과의 흔한 원인)
- list.pop(0) 은 뒤의 모든 원소를 한 칸씩 당기므로 O(N) 이다.
  원소가 10만 개인 큐에서 이것을 10만 번 하면 약 50억 번의 이동이 일어난다.
- 그래서 실제로는 collections.deque 의 popleft() (O(1)) 를 쓴다. 아래 DequeQueue 참고.
"""
from collections import deque


class ListQueue:
    """학습용: 리스트 앞에서 꺼내므로 remove 가 O(N)"""

    def __init__(self):
        self.items = []

    def is_empty(self) -> bool:
        return len(self.items) == 0

    def add(self, item):
        self.items.append(item)

    def remove(self):
        if self.is_empty():
            raise IndexError('remove from empty queue')
        return self.items.pop(0)

    def print_q(self):
        print('front ->  ' + ''.join('{:<8}'.format(item) for item in self.items) + '  <- rear')


class DequeQueue:
    """실전용: deque 를 사용하므로 add, remove 모두 O(1)"""

    def __init__(self):
        self.items = deque()

    def is_empty(self) -> bool:
        return len(self.items) == 0

    def add(self, item):
        self.items.append(item)

    def remove(self):
        if self.is_empty():
            raise IndexError('remove from empty queue')
        return self.items.popleft()


if __name__ == "__main__":
    queue = ListQueue()
    for fruit in ['apple', 'orange', 'cherry', 'pear']:
        queue.add(fruit)
    print('사과, 오렌지, 체리, 배 삽입 후:\t', end='')
    queue.print_q()
    queue.remove()
    print('remove한 후:\t\t', end='')
    queue.print_q()
    queue.remove()
    print('remove한 후:\t\t', end='')
    queue.print_q()
    queue.add('grape')
    print('포도 삽입 후:\t\t', end='')
    queue.print_q()
