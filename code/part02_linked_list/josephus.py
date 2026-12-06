"""
[보충 학습 / 대회 단골] 요세푸스 문제 (Josephus Problem)

문제
- 1번부터 N번까지 N명이 원을 이루어 앉아 있다. K번째 사람을 차례로 제거한다.
  제거되는 순서를 구하라. (백준 1158 '요세푸스 문제'와 같은 형식)

풀이 1: 원형 연결 리스트를 직접 만들어 시뮬레이션          O(N*K)
풀이 2: collections.deque 의 rotate 를 이용한 시뮬레이션   O(N*K)
풀이 3: 마지막 생존자만 필요하면 점화식                   O(N)
         J(1) = 0,  J(n) = (J(n-1) + K) % n    (0부터 번호를 매길 때)
"""
from collections import deque


def josephus_linked(people: int, step: int) -> list:
    """원형 연결 리스트로 제거 순서를 구한다."""
    class Node:
        def __init__(self, number):
            self.number = number
            self.next = None

    first = Node(1)
    tail = first
    for number in range(2, people + 1):        # 1 -> 2 -> ... -> N 연결
        tail.next = Node(number)
        tail = tail.next
    tail.next = first                           # N -> 1 로 원 만들기

    order = []
    prev = tail                                 # 현재 위치의 '바로 앞' 노드
    while len(order) < people:
        for _ in range(step - 1):               # step-1 명을 건너뛴다
            prev = prev.next
        removed = prev.next                     # step 번째 사람
        order.append(removed.number)
        prev.next = removed.next                # 원에서 제거
    return order


def josephus_deque(people: int, step: int) -> list:
    """deque.rotate(-k) 는 왼쪽으로 k 칸 회전한다."""
    circle = deque(range(1, people + 1))
    order = []
    while circle:
        circle.rotate(-(step - 1))              # step-1 명을 뒤로 보낸다
        order.append(circle.popleft())          # 맨 앞 사람 제거
    return order


def josephus_survivor(people: int, step: int) -> int:
    """마지막까지 남는 사람의 번호(1부터)를 점화식으로 구한다."""
    survivor = 0
    for circle_size in range(2, people + 1):
        survivor = (survivor + step) % circle_size
    return survivor + 1


if __name__ == "__main__":
    print(josephus_linked(7, 3))      # [3, 6, 2, 7, 5, 1, 4]
    print(josephus_deque(7, 3))
    print(josephus_survivor(7, 3))    # 4
