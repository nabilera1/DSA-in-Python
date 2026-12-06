"""
[프로그램 2-3, 2-4] 이중 연결 리스트 (Doubly Linked List)

핵심 아이디어
- 노드가 이전(prev)과 다음(next)을 모두 가리킨다. 그래서 '앞 노드'를 몰라도 삭제할 수 있다.
- 실제 데이터가 없는 '더미 노드' head 와 tail 을 양 끝에 둔다.
  그러면 '비어 있는 리스트', '맨 앞', '맨 뒤' 같은 특수한 경우를 따로 처리할 필요가 없다.

    head <=> [apple] <=> [pear] <=> [orange] <=> tail
   (더미)                                       (더미)

시간 복잡도: 노드 p 를 알고 있으면 삽입/삭제 모두 O(1)

원본 코드와 달라진 점
- 원본도 self.size 속성이 size() 메서드를 덮어쓰는 문제가 있어 count 로 바꾸었다.
- 원본은 EmptyError 를 정의만 하고 쓰지 않았다. 빈 리스트에서 delete 하면 더미 노드를 지우는
  위험이 있으므로 예외를 발생시키도록 하였다.
"""


class EmptyError(Exception):
    pass


class DList:
    class Node:
        def __init__(self, item, prev, link):
            self.item = item
            self.prev = prev
            self.next = link

    def __init__(self):
        self.head = self.Node(None, None, None)          # 앞쪽 더미 노드
        self.tail = self.Node(None, self.head, None)     # 뒤쪽 더미 노드
        self.head.next = self.tail
        self.count = 0

    def size(self) -> int:
        return self.count

    def is_empty(self) -> bool:
        return self.count == 0

    def insert_before(self, node, item):
        """node 바로 앞에 새 노드를 넣는다."""
        before = node.prev
        new_node = self.Node(item, before, node)
        before.next = new_node
        node.prev = new_node
        self.count += 1

    def insert_after(self, node, item):
        """node 바로 뒤에 새 노드를 넣는다."""
        after = node.next
        new_node = self.Node(item, node, after)
        after.prev = new_node
        node.next = new_node
        self.count += 1

    def delete(self, node):
        """node 를 리스트에서 떼어내고 그 데이터를 반환한다."""
        if self.is_empty() or node is self.head or node is self.tail:
            raise EmptyError('삭제할 수 있는 노드가 아님')
        before, after = node.prev, node.next
        before.next = after          # 앞 노드가 뒤 노드를 가리키게
        after.prev = before          # 뒤 노드가 앞 노드를 가리키게
        self.count -= 1
        return node.item

    def to_list(self) -> list:
        items = []
        current = self.head.next
        while current is not self.tail:
            items.append(current.item)
            current = current.next
        return items

    def print_list(self):
        print(' <=> '.join(str(item) for item in self.to_list()) if self.count else '리스트 비어있음')


if __name__ == "__main__":
    fruits = DList()
    fruits.insert_after(fruits.head, 'apple')
    fruits.insert_before(fruits.tail, 'orange')
    fruits.insert_before(fruits.tail, 'cherry')
    fruits.insert_after(fruits.head.next, 'pear')
    fruits.print_list()                       # apple <=> pear <=> orange <=> cherry
    print('마지막 노드 삭제 후:\t', end='')
    fruits.delete(fruits.tail.prev)
    fruits.print_list()
    print('맨 끝에 포도 삽입 후:\t', end='')
    fruits.insert_before(fruits.tail, 'grape')
    fruits.print_list()
    for _ in range(4):
        print('첫 노드 삭제 후:\t', end='')
        fruits.delete(fruits.head.next)
        fruits.print_list()
