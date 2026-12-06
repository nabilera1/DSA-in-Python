PART = {'no': 2, 'title': '연결 리스트', 'slug': 'part02_linked_list',
        'page': 'pages/03-part02-linked-list.md'}

HELPERS = '''
class ListNode:
    """단순 연결 리스트의 노드"""
    def __init__(self, item, link=None):
        self.item = item
        self.next = link


def build_list(values, cycle_pos=-1):
    """파이썬 리스트 -> 연결 리스트. cycle_pos >= 0 이면 마지막 노드가 그 위치의 노드를 가리킨다."""
    head = None
    nodes = []
    for value in reversed(values):
        head = ListNode(value, head)
    current = head
    while current is not None:
        nodes.append(current)
        current = current.next
    if cycle_pos >= 0 and nodes:
        nodes[-1].next = nodes[cycle_pos]
    return head


def to_pylist(head, limit=10**6):
    """연결 리스트 -> 파이썬 리스트 (사이클 대비 최대 limit 개)"""
    items = []
    while head is not None and len(items) < limit:
        items.append(head.item)
        head = head.next
    return items
'''

RECAP = """
- **단순 연결 리스트**: 노드 = [데이터 | next]. `head`에서 시작해 `next`를 따라간다. 마지막 노드의 `next`는 `None`.
- 맨 앞 삽입/삭제는 O(1), 탐색은 O(N). 파이썬 리스트(배열)와 장단점이 반대이다.
- **이중 연결 리스트**: `prev`, `next`를 모두 가진다. 양 끝의 더미 노드(head, tail)를 두면 경계 처리가 사라진다.
- **원형 연결 리스트**: 마지막 노드가 첫 노드를 가리킨다. `last`만 기억해도 맨 앞(`last.next`)과 맨 뒤에 O(1)로 접근한다.
- 연결을 바꿀 때는 **순서**가 중요하다. 새 노드가 다음 노드를 먼저 가리키고, 그 다음에 앞 노드가 새 노드를 가리킨다.
- 대회 기법: **두 포인터(느린/빠른 포인터)** 로 가운데 찾기, 사이클 찾기.
"""

QUIZ = [
    {'q': '단순 연결 리스트에서 시간 복잡도가 O(1)인 연산은?',
     'options': ['k번째 노드 찾기', '맨 앞에 노드 삽입', '마지막 노드 삭제 (tail 참조 없음)', '값으로 노드 탐색'],
     'answer': 'B', 'explain': 'head 만 바꾸면 되므로 O(1). 나머지는 앞에서부터 따라가야 한다.'},
    {'q': '노드 p 뒤에 새 노드 n 을 넣는 올바른 순서는?',
     'options': ['p.next = n 다음에 n.next = p.next', 'n.next = p.next 다음에 p.next = n',
                 'n.next = p 다음에 p.next = n', 'p.next = None 다음에 p.next = n'], 'answer': 'B',
     'explain': 'p.next 를 먼저 바꾸면 원래 다음 노드의 위치를 잃어버린다.'},
    {'q': '이중 연결 리스트에서 더미 head, tail 노드를 두는 가장 큰 이유는?',
     'options': ['메모리를 아끼기 위해', '빈 리스트, 맨 앞, 맨 뒤 같은 특수한 경우를 없애기 위해',
                 '탐색을 O(log N)으로 만들기 위해', '정렬을 자동으로 하기 위해'], 'answer': 'B',
     'explain': '모든 실제 노드의 앞뒤에 항상 노드가 있으므로 삽입/삭제 코드가 한 가지로 통일된다.'},
    {'q': '원형 연결 리스트에서 last 참조만 가지고 있을 때 첫 노드는?',
     'options': ['last', 'last.next', 'last.prev', 'None'], 'answer': 'B',
     'explain': '마지막 노드의 다음이 첫 노드이다.'},
    {'q': '느린 포인터는 1칸, 빠른 포인터는 2칸씩 이동한다. 리스트에 사이클이 있으면?',
     'options': ['빠른 포인터가 None 에 도달한다', '두 포인터가 언젠가 같은 노드에서 만난다',
                 '느린 포인터가 먼저 끝난다', '항상 첫 노드에서만 만난다'], 'answer': 'B',
     'explain': '플로이드의 토끼와 거북이 알고리즘. 사이클 안에서는 간격이 매번 1씩 줄어 반드시 만난다.'},
]


def gen_values(rng):
    return [([rng.randint(0, 50) for _ in range(rng.randint(0, 15))],) for _ in range(10)] + [(list(range(50000)),)]


def gen_middle(rng):
    return [([rng.randint(0, 50) for _ in range(rng.randint(1, 15))],) for _ in range(10)] + [(list(range(50001)),)]


def gen_josephus(rng):
    tests = [(rng.randint(1, 30), rng.randint(1, 8)) for _ in range(10)]
    tests.append((1, 1))
    tests.append((5000, 7))
    return tests


def gen_merge(rng):
    tests = []
    for _ in range(10):
        first = sorted(rng.randint(0, 30) for _ in range(rng.randint(0, 10)))
        second = sorted(rng.randint(0, 30) for _ in range(rng.randint(0, 10)))
        tests.append((first, second))
    tests.append((list(range(0, 60000, 2)), list(range(1, 60000, 2))))
    return tests


def gen_cycle(rng):
    tests = []
    for _ in range(12):
        size = rng.randint(0, 20)
        position = rng.randint(-1, size - 1) if size else -1
        tests.append(([rng.randint(0, 9) for _ in range(size)], position))
    tests.append((list(range(100000)), 50000))
    tests.append((list(range(100000)), -1))
    return tests


PROBLEMS = [
    {
        'id': 'P2-1', 'level': '하', 'title': '연결 리스트의 길이와 합', 'func': 'length_and_sum', 'seed': 201,
        'statement': """
연결 리스트의 `head`가 주어진다. 노드 수와 모든 노드 값의 합을 `(노드 수, 합)`으로 반환하라.
빈 리스트(`head`가 `None`)이면 `(0, 0)`이다.
""",
        'stub': """
def length_and_sum(head):
    # current = head 에서 시작해 current.next 를 따라가 보세요
    pass
""",
        'solution': """
def length_and_sum(head):
    count, total = 0, 0
    current = head
    while current is not None:
        count += 1
        total += current.item
        current = current.next
    return (count, total)
""",
        'explanation': """
연결 리스트 순회의 기본형이다. `while current is not None` 조건과 `current = current.next` 이동은 모든 연결 리스트 문제에 쓰인다. O(N)이다.
""",
        'call': 'lambda f, values: f(build_list(values))',
        'examples': [(([3, 1, 4],), (3, 8)), (([],), (0, 0))],
        'gen': gen_values,
    },
    {
        'id': 'P2-2', 'level': '중', 'title': '연결 리스트 뒤집기', 'func': 'reverse_list', 'seed': 202,
        'statement': """
연결 리스트를 **새 노드를 만들지 않고** 뒤집은 뒤, 새로운 `head`를 반환하라.
(연습문제 2-39) 예: 1 -> 2 -> 3 은 3 -> 2 -> 1 이 된다.
""",
        'stub': """
def reverse_list(head):
    # prev, current 두 참조를 사용해 next 방향을 하나씩 바꿔 보세요
    pass
""",
        'solution': """
def reverse_list(head):
    prev = None
    current = head
    while current is not None:
        following = current.next   # 1) 다음 노드를 잃어버리지 않게 기억
        current.next = prev        # 2) 방향 뒤집기
        prev = current             # 3) 한 칸씩 전진
        current = following
    return prev                    # 마지막 노드가 새 head
""",
        'explanation': """
세 개의 참조(prev, current, following)로 화살표 방향을 하나씩 바꾼다. 추가 메모리 O(1), 시간 O(N)이다.
`following`을 먼저 저장하지 않으면 `current.next`를 바꾸는 순간 나머지 리스트를 잃어버린다.
""",
        'call': 'lambda f, values: to_pylist(f(build_list(values)))',
        'examples': [(([1, 2, 3],), [3, 2, 1]), (([],), []), (([7],), [7])],
        'gen': gen_values,
    },
    {
        'id': 'P2-3', 'level': '중', 'title': '가운데 노드 찾기 (한 번만 순회)', 'func': 'find_middle', 'seed': 203,
        'statement': """
노드가 1개 이상인 연결 리스트에서 가운데 노드의 값을 반환하라. 노드 수가 N이면 0부터 셀 때 `N // 2`번째 노드이다.
(짝수 개이면 가운데 두 개 중 뒤쪽) 길이를 미리 세지 말고 **한 번의 순회**로 구하라. (연습문제 2-42)
""",
        'stub': """
def find_middle(head):
    # 느린 포인터는 1칸, 빠른 포인터는 2칸씩 이동
    pass
""",
        'solution': """
def find_middle(head):
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next          # 1칸
        fast = fast.next.next     # 2칸
    return slow.item              # fast 가 끝에 닿을 때 slow 는 가운데
""",
        'explanation': """
빠른 포인터가 2배 속도로 움직이므로 빠른 포인터가 끝에 닿을 때 느린 포인터는 정확히 절반 지점에 있다.
노드 수가 짝수이면 slow가 N/2번째 노드에서 멈춘다. 이 '두 포인터' 기법은 사이클 탐지에도 그대로 쓰인다.
""",
        'call': 'lambda f, values: f(build_list(values))',
        'examples': [(([1, 2, 3, 4, 5],), 3), (([1, 2, 3, 4],), 3), (([9],), 9)],
        'gen': gen_middle,
    },
    {
        'id': 'P2-4', 'level': '중', 'title': '요세푸스 순열', 'func': 'josephus', 'seed': 204,
        'statement': """
1번부터 `people`번까지 원을 이루어 앉아 있다. 순서대로 `step`번째 사람을 제거하는 일을 모두 제거될 때까지 반복한다.
제거되는 순서를 리스트로 반환하라. 원형 연결 리스트 또는 `collections.deque`를 사용해 보자.
""",
        'source': '백준 1158 요세푸스 문제',
        'stub': """
def josephus(people, step):
    order = []
    # 여기에 코드를 작성하세요
    return order
""",
        'solution': """
from collections import deque

def josephus(people, step):
    circle = deque(range(1, people + 1))
    order = []
    while circle:
        circle.rotate(-(step - 1))     # step-1 명을 맨 뒤로 보낸다
        order.append(circle.popleft()) # step 번째 사람 제거
    return order
""",
        'explanation': """
원형 구조는 `deque.rotate`로 간단하게 흉내 낼 수 있다. 한 명을 제거하는 데 O(step)이므로 전체는 O(N*K)이다.
리스트의 `pop(index)`로 구현하면 원소 이동 때문에 O(N^2)이지만, N이 5000 정도이면 둘 다 통과한다.
""",
        'examples': [((7, 3), [3, 6, 2, 7, 5, 1, 4]), ((1, 1), [1]), ((5, 1), [1, 2, 3, 4, 5])],
        'gen': gen_josephus,
    },
    {
        'id': 'P2-5', 'level': '상', 'title': '정렬된 두 연결 리스트 합치기', 'func': 'merge_sorted', 'seed': 205,
        'statement': """
오름차순으로 정렬된 두 연결 리스트의 head `first`, `second`가 주어진다. 두 리스트의 노드를 다시 연결하여
하나의 정렬된 연결 리스트를 만들고 그 head를 반환하라. 값이 같으면 `first`의 노드가 앞에 온다. (연습문제 2-37)
""",
        'stub': """
def merge_sorted(first, second):
    # 힌트: 값이 없는 더미 노드 ListNode(None) 을 하나 만들고 그 뒤에 이어 붙이면 편하다
    pass
""",
        'solution': """
def merge_sorted(first, second):
    dummy = ListNode(None)          # 결과 리스트의 앞에 두는 더미 노드
    tail = dummy
    while first is not None and second is not None:
        if first.item <= second.item:     # 같으면 first 먼저 (안정성)
            tail.next, first = first, first.next
        else:
            tail.next, second = second, second.next
        tail = tail.next
    tail.next = first if first is not None else second   # 남은 쪽을 통째로 연결
    return dummy.next
""",
        'explanation': """
합병 정렬의 '합병' 단계와 같다. 더미 노드를 쓰면 결과의 첫 노드를 정하는 특수한 경우가 사라진다.
새 노드를 만들지 않고 연결만 바꾸므로 추가 메모리는 O(1), 시간은 O(N + M)이다.
""",
        'call': 'lambda f, one, two: to_pylist(f(build_list(one), build_list(two)))',
        'examples': [(([1, 3, 5], [2, 3, 6]), [1, 2, 3, 3, 5, 6]), (([], [4]), [4]), (([], []), [])],
        'gen': gen_merge,
    },
    {
        'id': 'P2-6', 'level': '상', 'title': '사이클 찾기', 'func': 'has_cycle', 'seed': 206,
        'statement': """
연결 리스트의 head가 주어진다. 리스트에 사이클이 있으면(어떤 노드를 따라가다 다시 만나면) `True`, 없으면 `False`를 반환하라.
추가 메모리 O(1)로 해결해 보자. (연습문제 2-43, 테스트 입력의 두 번째 값은 사이클이 시작되는 위치이며 -1이면 사이클 없음)
""",
        'stub': """
def has_cycle(head):
    # 집합(set)에 방문한 노드를 저장해도 되지만, 두 포인터로도 풀어 보세요
    pass
""",
        'solution': """
def has_cycle(head):
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:          # 같은 '노드 객체'인지 비교 (값 비교 == 가 아님)
            return True
    return False
""",
        'explanation': """
플로이드의 사이클 탐지(토끼와 거북이) 알고리즘이다. 사이클이 없으면 빠른 포인터가 None에 닿고,
사이클이 있으면 두 포인터의 간격이 한 번에 1씩 줄어 반드시 만난다. 시간 O(N), 메모리 O(1)이다.
값이 같은 노드가 여러 개 있을 수 있으므로 `==`가 아니라 `is`로 같은 객체인지 비교해야 한다.
""",
        'call': 'lambda f, values, pos: f(build_list(values, pos))',
        'examples': [(([3, 2, 0, 4], 1), True), (([1, 2], -1), False), (([1], 0), True)],
        'gen': gen_cycle,
    },
]
