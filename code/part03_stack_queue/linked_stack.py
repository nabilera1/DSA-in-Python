"""
[프로그램 3-2] 단순 연결 리스트로 구현한 스택

- top 이 연결 리스트의 첫 노드(head)를 가리킨다.
- push = 맨 앞 삽입, pop = 맨 앞 삭제 이므로 둘 다 O(1).

원본 코드와 달라진 점
- 원본은 global top, global size 를 사용했다. 전역 변수는 프로그램이 커지면 추적이 어렵기 때문에
  클래스 안의 속성으로 옮겼다.
"""


class LinkedStack:
    class Node:
        def __init__(self, item, link):
            self.item = item
            self.next = link

    def __init__(self):
        self.top = None
        self.count = 0

    def is_empty(self) -> bool:
        return self.count == 0

    def size(self) -> int:
        return self.count

    def push(self, item):
        self.top = self.Node(item, self.top)   # 새 노드가 기존 top 을 가리키고, top 이 새 노드가 된다
        self.count += 1

    def peek(self):
        if self.is_empty():
            raise IndexError('peek from empty stack')
        return self.top.item

    def pop(self):
        if self.is_empty():
            raise IndexError('pop from empty stack')
        top_item = self.top.item
        self.top = self.top.next
        self.count -= 1
        return top_item

    def to_list(self) -> list:
        """top 부터 아래 방향으로 데이터를 모은다."""
        items, current = [], self.top
        while current is not None:
            items.append(current.item)
            current = current.next
        return items

    def print_stack(self):
        print('top ->\t' + ' -> '.join(str(item) for item in self.to_list()))


if __name__ == "__main__":
    stack = LinkedStack()
    for fruit in ['apple', 'orange', 'cherry']:
        stack.push(fruit)
    print('사과, 오렌지, 체리 push 후:\t', end='')
    stack.print_stack()
    print('top 항목:', stack.peek())
    stack.push('pear')
    print('배 push 후:\t\t', end='')
    stack.print_stack()
    stack.pop()
    stack.push('grape')
    print('pop(), 포도 push 후:\t', end='')
    stack.print_stack()
