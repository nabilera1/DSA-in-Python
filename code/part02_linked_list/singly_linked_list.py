"""
[프로그램 2-1, 2-2] 단순 연결 리스트 (Singly Linked List)

핵심 아이디어
- 각 노드는 [데이터 | 다음 노드 참조] 두 칸으로 이루어진다.
- head 는 첫 노드를 가리킨다. 마지막 노드의 next 는 None 이다.

    head
     |
    [pear|*]-->[apple|*]-->[orange|*]-->[cherry|None]

연산별 시간 복잡도
- insert_front, delete_front           : O(1)
- insert_after(p), delete_after(p)     : O(1)  (p 를 이미 알고 있을 때)
- search(target)                       : O(N)  (앞에서부터 따라가야 함)

원본 코드의 문제점과 수정 내용 (teacher/원본코드_검토노트.md 참고)
1) 원본은 생성자에서 self.size = 0 으로 '속성'을 만들어, 같은 이름의 '메서드' size() 를 덮어쓴다.
   그래서 s.size() 를 호출하면 TypeError: 'int' object is not callable 이 발생한다.
   -> 개수를 저장하는 속성 이름을 count 로 바꾸고, size() 메서드는 그대로 둔다.
2) 원본 delete_after 는 리스트가 비어 있다는 메시지를 출력한 뒤에도 계속 진행해 오류가 난다.
   또 p 가 마지막 노드이면 p.next 가 None 이라 오류가 난다. -> 두 경우를 모두 막았다.
"""


class EmptyError(Exception):
    """비어 있는 리스트에서 삭제하려 할 때 발생시키는 예외"""


class SList:
    class Node:
        def __init__(self, item, link):
            self.item = item      # 저장할 데이터
            self.next = link      # 다음 노드에 대한 참조

    def __init__(self):
        self.head = None          # 첫 노드
        self.count = 0            # 노드 수

    def size(self) -> int:
        return self.count

    def is_empty(self) -> bool:
        return self.count == 0

    def insert_front(self, item):
        """맨 앞에 새 노드를 넣는다. 새 노드의 next 가 '이전의 head' 를 가리키게 하면 된다."""
        self.head = self.Node(item, self.head)   # 비어 있을 때도 self.head 가 None 이므로 같은 식으로 처리됨
        self.count += 1

    def insert_after(self, item, prev_node):
        """prev_node 바로 뒤에 새 노드를 넣는다.
        순서가 중요하다: 새 노드가 prev_node.next 를 먼저 가리키고, 그 다음 prev_node 가 새 노드를 가리킨다.
        """
        prev_node.next = self.Node(item, prev_node.next)
        self.count += 1

    def delete_front(self):
        """맨 앞 노드를 삭제하고 그 데이터를 반환한다."""
        if self.is_empty():
            raise EmptyError('리스트가 비어 있어 삭제할 수 없음')
        removed = self.head
        self.head = removed.next
        self.count -= 1
        return removed.item

    def delete_after(self, prev_node):
        """prev_node 의 다음 노드를 삭제하고 그 데이터를 반환한다."""
        if self.is_empty() or prev_node.next is None:
            raise EmptyError('삭제할 다음 노드가 없음')
        removed = prev_node.next
        prev_node.next = removed.next     # removed 를 건너뛰도록 연결을 바꾼다
        self.count -= 1
        return removed.item

    def search(self, target):
        """target 을 가진 노드가 몇 번째(0부터)인지 반환한다. 없으면 None."""
        current = self.head
        position = 0
        while current is not None:
            if current.item == target:
                return position
            current = current.next
            position += 1
        return None

    def to_list(self) -> list:
        """연결 리스트의 데이터를 파이썬 리스트로 모아 반환한다. (출력과 테스트용)"""
        items = []
        current = self.head
        while current is not None:
            items.append(current.item)
            current = current.next
        return items

    def print_list(self):
        print(' -> '.join(str(item) for item in self.to_list()) if self.count else '리스트 비어있음')


if __name__ == "__main__":
    fruits = SList()
    fruits.insert_front('orange')
    fruits.insert_front('apple')
    fruits.insert_after('cherry', fruits.head.next)   # orange 뒤에 cherry
    fruits.insert_front('pear')
    fruits.print_list()                                # pear -> apple -> orange -> cherry
    print('체리는 %d번째 노드에 있다.' % fruits.search('cherry'))
    print('배는 %d번째 노드에 있다.' % fruits.search('pear'))
    print('키위는', fruits.search('kiwi'))

    print('배 다음 노드를 삭제한 후:\t\t', end=' ')
    fruits.delete_after(fruits.head)
    fruits.print_list()
    print('첫 노드를 삭제한 후:\t\t\t', end=' ')
    fruits.delete_front()
    fruits.print_list()
    print('첫 노드로 망고, 딸기를 삽입한 후:\t', end=' ')
    fruits.insert_front('mango')
    fruits.insert_front('strawberry')
    fruits.print_list()
    fruits.delete_after(fruits.head.next.next)
    print('오렌지 다음 노드를 삭제한 후:\t\t', end=' ')
    fruits.print_list()
