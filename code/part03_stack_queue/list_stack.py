"""
[프로그램 3-1] 파이썬 리스트로 구현한 스택 (Stack)

스택: 가장 나중에 넣은 것을 가장 먼저 꺼낸다. LIFO (Last In, First Out)
- push : 맨 위(top)에 넣기      -> list.append()   O(1)
- pop  : 맨 위에서 꺼내기       -> list.pop()      O(1)
- peek : 맨 위 값 보기(꺼내지 않음) -> list[-1]     O(1)

리스트의 '끝'을 top 으로 쓰는 것이 핵심이다. 리스트의 앞(0번)을 top 으로 쓰면 O(N) 이 된다.

원본 코드와 달라진 점
- 원본은 전역 변수 stack 과 함수 3개로 만들었다. 스택을 여러 개 쓸 수 있도록 클래스로 묶었다.
- 원본 pop() 은 빈 스택에서 조용히 None 을 반환한다. 대회/실무에서는 이런 실수를 바로 알 수 있게
  예외를 발생시키는 편이 안전하므로 IndexError 를 발생시킨다.
"""


class ListStack:
    def __init__(self):
        self.items = []          # 리스트의 끝(-1)이 top

    def is_empty(self) -> bool:
        return len(self.items) == 0

    def size(self) -> int:
        return len(self.items)

    def push(self, item):
        self.items.append(item)

    def peek(self):
        if self.is_empty():
            raise IndexError('peek from empty stack')
        return self.items[-1]

    def pop(self):
        if self.is_empty():
            raise IndexError('pop from empty stack')
        return self.items.pop()


if __name__ == "__main__":
    stack = ListStack()
    for fruit in ['apple', 'orange', 'cherry']:
        stack.push(fruit)
    print('사과, 오렌지, 체리 push 후:\t', stack.items, '\t<- top')
    print('top 항목:', stack.peek())
    stack.push('pear')
    print('배 push 후:\t\t', stack.items, '\t<- top')
    stack.pop()
    stack.push('grape')
    print('pop(), 포도 push 후:\t', stack.items, '\t<- top')
