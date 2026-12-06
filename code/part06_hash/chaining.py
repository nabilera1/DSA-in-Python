"""
[프로그램 6-6 chaining] 폐쇄 주소 방식: 체이닝 (Separate Chaining)

- 테이블의 각 칸이 '연결 리스트의 머리'가 된다. 충돌한 키는 같은 칸의 연결 리스트에 붙는다.
- 적재율 alpha = N / M 일 때 평균 탐색 시간 O(1 + alpha)
- 개방 주소 방식과 달리 테이블이 '가득 찰' 일이 없고, 삭제도 간단하다.
- 자바의 HashMap 은 체이닝을 쓰고, 한 칸의 체인이 길어지면 레드-블랙 트리로 바꾼다.
  파이썬의 dict 는 개방 주소 방식을 쓴다.

원본 코드와 달라진 점
- 원본은 테이블을 size+1 칸으로 만들었는데 해시값은 0 ~ size-1 이므로 1칸이 낭비된다. -> size 칸.
- 체인에서 키를 지우는 delete 연산을 추가했다.
"""


class Chaining:
    class Node:
        def __init__(self, key, value, link):
            self.key = key
            self.value = value
            self.next = link

    def __init__(self, size: int):
        self.capacity = size
        self.buckets = [None] * size

    def hash(self, key) -> int:
        return key % self.capacity

    def put(self, key, value):
        index = self.hash(key)
        node = self.buckets[index]
        while node is not None:                    # 이미 있으면 갱신
            if node.key == key:
                node.value = value
                return
            node = node.next
        self.buckets[index] = self.Node(key, value, self.buckets[index])   # 체인 맨 앞에 삽입 O(1)

    def get(self, key):
        node = self.buckets[self.hash(key)]
        while node is not None:
            if node.key == key:
                return node.value
            node = node.next
        return None

    def delete(self, key) -> bool:
        index = self.hash(key)
        prev, node = None, self.buckets[index]
        while node is not None:
            if node.key == key:
                if prev is None:
                    self.buckets[index] = node.next
                else:
                    prev.next = node.next
                return True
            prev, node = node, node.next
        return False

    def chain(self, index) -> list:
        keys, node = [], self.buckets[index]
        while node is not None:
            keys.append(node.key)
            node = node.next
        return keys

    def print_table(self):
        for index in range(self.capacity):
            node = self.buckets[index]
            line = '%2d' % index
            while node is not None:
                line += '-->[%s, %s]' % (node.key, node.value)
                node = node.next
            print(line)


if __name__ == "__main__":
    table = Chaining(13)
    for key, fruit in [(25, 'grape'), (37, 'apple'), (18, 'banana'), (55, 'cherry'),
                       (22, 'mango'), (35, 'lime'), (50, 'orange'), (63, 'watermelon')]:
        table.put(key, fruit)
    print('탐색 결과:')
    print('50의 data =', table.get(50))
    print('63의 data =', table.get(63))
    print('해시 테이블:')
    table.print_table()
