"""
[프로그램 3-4] 단순 연결 리스트로 구현한 큐

- front: 첫 노드(꺼내는 쪽), rear: 마지막 노드(넣는 쪽)
- 넣기는 rear 뒤에, 꺼내기는 front 에서 하므로 둘 다 O(1).
- 마지막 원소를 꺼내 큐가 비면 rear 도 None 으로 만들어야 한다. (자주 하는 실수)
"""


class EmptyError(Exception):
    pass


class LinkedQueue:
    class _Node:
        def __init__(self, item, link):
            self.item = item
            self.next = link

    def __init__(self):
        self.front = None
        self.rear = None
        self.count = 0

    def size(self) -> int:
        return self.count

    def is_empty(self) -> bool:
        return self.count == 0

    def add(self, item):
        new_node = self._Node(item, None)
        if self.is_empty():
            self.front = new_node          # 첫 원소는 front 이자 rear
        else:
            self.rear.next = new_node      # 기존 마지막 노드 뒤에 연결
        self.rear = new_node
        self.count += 1

    def remove(self):
        if self.is_empty():
            raise EmptyError('Queue 비어있음')
        front_item = self.front.item
        self.front = self.front.next
        self.count -= 1
        if self.is_empty():
            self.rear = None               # 비었으면 rear 도 정리
        return front_item

    def to_list(self) -> list:
        items, current = [], self.front
        while current is not None:
            items.append(current.item)
            current = current.next
        return items

    def print_q(self):
        print('front:  ' + '  ->  '.join(str(item) for item in self.to_list()) + '  :rear')


if __name__ == "__main__":
    queue = LinkedQueue()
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
