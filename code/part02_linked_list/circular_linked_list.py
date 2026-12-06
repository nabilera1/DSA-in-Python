"""
[프로그램 2-5, 2-6] 원형 연결 리스트 (Circular Linked List)

핵심 아이디어
- 마지막 노드의 next 가 None 이 아니라 '첫 노드'를 가리킨다.
- head 대신 last(마지막 노드)만 기억한다. 그러면
    첫 노드 = last.next   -> 맨 앞 삽입/삭제가 O(1)
    마지막 노드 = last    -> 맨 뒤 삽입도 O(1) (삽입 후 last 만 옮기면 됨)

    last
     |
    [apple] -> [orange] -> [cherry] -> [pear] --+
       ^                                         |
       +-----------------------------------------+   (pear 가 last 일 때)

활용: 라운드 로빈 CPU 스케줄링, 요세푸스 문제, 멀티플레이어 게임의 차례 돌리기
"""


class EmptyError(Exception):
    pass


class CList:
    class Node:
        def __init__(self, item, link):
            self.item = item
            self.next = link

    def __init__(self):
        self.last = None      # 마지막 노드
        self.count = 0

    def no_items(self) -> int:
        return self.count

    def is_empty(self) -> bool:
        return self.count == 0

    def insert(self, item):
        """맨 앞(last.next 자리)에 새 노드를 넣는다."""
        new_node = self.Node(item, None)
        if self.is_empty():
            new_node.next = new_node        # 노드가 하나뿐이면 자기 자신을 가리킨다
            self.last = new_node
        else:
            new_node.next = self.last.next  # 새 노드 -> 기존 첫 노드
            self.last.next = new_node       # 마지막 노드 -> 새 노드 (새 노드가 첫 노드가 됨)
        self.count += 1

    def first(self):
        if self.is_empty():
            raise EmptyError('Underflow')
        return self.last.next.item

    def delete(self):
        """첫 노드를 삭제하고 그 데이터를 반환한다."""
        if self.is_empty():
            raise EmptyError('Underflow')
        first_node = self.last.next
        if self.count == 1:                 # 하나뿐인 노드를 지우면 빈 리스트
            self.last = None
        else:
            self.last.next = first_node.next
        self.count -= 1
        return first_node.item

    def to_list(self) -> list:
        items = []
        if self.is_empty():
            return items
        current = self.last.next
        for _ in range(self.count):         # 원형이므로 개수만큼만 돈다 (무한 루프 방지)
            items.append(current.item)
            current = current.next
        return items

    def print_list(self):
        print(' -> '.join(str(item) for item in self.to_list()) if self.count else '리스트 비어있음')


if __name__ == "__main__":
    fruits = CList()
    for name in ['pear', 'cherry', 'orange', 'apple']:
        fruits.insert(name)
    fruits.print_list()                        # apple -> orange -> cherry -> pear
    print('s의 길이 =', fruits.no_items())
    print('s의 첫 항목 :', fruits.first())
    for _ in range(4):
        fruits.delete()
        print('첫 노드 삭제 후: ', end='')
        fruits.print_list()
