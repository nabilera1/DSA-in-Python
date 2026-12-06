PART = {'no': 4, 'title': '트리와 힙', 'slug': 'part04_tree',
        'page': 'pages/05-part04-tree.md'}

RECAP = """
- **트리**: 사이클이 없는 연결 구조. 루트, 부모, 자식, 리프, 높이 같은 용어를 정확히 구분한다.
- **이진 트리**의 순회: 전위(노드-왼-오), 중위(왼-노드-오), 후위(왼-오-노드), 레벨(큐 사용). 모두 O(N).
- **완전 이진 트리**는 리스트에 빈틈없이 저장된다. 1번부터 쓰면 자식은 2i, 2i+1, 부모는 i//2.
- **이진 힙**: 부모 <= 자식(최소 힙). 삽입은 upheap, 최솟값 삭제는 downheap, 둘 다 O(log N). 힙 만들기는 O(N).
- 파이썬 `heapq`는 0번부터 쓰는 최소 힙. 최대 힙이 필요하면 부호를 바꿔 넣는다.
- 대회 단골: 우선순위 큐(작업 스케줄링, 다익스트라), '가장 작은 두 개를 합치기'(허프만 코드), 중앙값 유지(힙 두 개)
"""

QUIZ = [
    {'q': '노드가 N개인 이진 트리의 간선(edge) 수는?',
     'options': ['N', 'N - 1', 'N + 1', '2N'], 'answer': 'B',
     'explain': '루트를 제외한 모든 노드가 부모로 가는 간선을 정확히 하나씩 가진다.'},
    {'q': '1번 인덱스부터 저장한 완전 이진 트리에서 인덱스 13 노드의 부모 인덱스는?',
     'options': ['5', '6', '7', '26'], 'answer': 'B', 'explain': '부모 = 13 // 2 = 6'},
    {'q': '이진 탐색 트리를 중위 순회하면 키가 어떤 순서로 나오는가?',
     'options': ['삽입한 순서', '오름차순', '내림차순', '레벨 순서'], 'answer': 'B',
     'explain': '왼쪽(작은 값) -> 노드 -> 오른쪽(큰 값) 순서로 방문하기 때문이다.'},
    {'q': 'N개의 원소로 이진 힙을 만드는 bottom-up 방식(create_heap)의 시간 복잡도는?',
     'options': ['O(log N)', 'O(N)', 'O(N log N)', 'O(N^2)'], 'answer': 'B',
     'explain': '대부분의 노드가 아래쪽에 있어 내려가는 거리가 짧다. 합을 계산하면 O(N)이 된다.'},
    {'q': '최소 힙 [1, 3, 2, 7, 4] (0번부터 저장)에서 최솟값을 삭제한 직후의 리스트는?',
     'options': ['[2, 3, 4, 7]', '[2, 3, 7, 4]', '[3, 4, 2, 7]', '[2, 4, 3, 7]'], 'answer': 'A',
     'explain': '마지막 원소 4 를 루트로 옮기고, 더 작은 자식 2 와 교환하면 [2, 3, 4, 7].'},
]


def gen_traversals(rng):
    tests = []
    for _ in range(12):
        size = rng.randint(1, 26)
        names = [chr(ord('A') + index) for index in range(size)]
        children = {name: ['.', '.'] for name in names}
        for index in range(1, size):
            while True:
                parent = names[rng.randint(0, index - 1)]
                side = rng.randint(0, 1)
                if children[parent][side] == '.':
                    children[parent][side] = names[index]
                    break
        order = names[:]
        rng.shuffle(order)
        tests.append(([[name, children[name][0], children[name][1]] for name in order],))
    return tests


def gen_is_heap(rng):
    import heapq
    tests = []
    for _ in range(12):
        values = [rng.randint(0, 30) for _ in range(rng.randint(0, 15))]
        if rng.random() < 0.5:
            heapq.heapify(values)
        tests.append((values,))
    tests.append((list(range(100000)),))
    return tests


def gen_heap_ops(rng):
    tests = []
    for _ in range(10):
        tests.append(([rng.choice([0, rng.randint(1, 50)]) for _ in range(rng.randint(1, 20))],))
    big = [rng.randint(1, 10**9) for _ in range(100000)] + [0] * 100001
    tests.append((big,))
    return tests


def gen_merge(rng):
    tests = [([rng.randint(1, 100) for _ in range(rng.randint(1, 12))],) for _ in range(12)]
    tests.append(([rng.randint(1, 1000) for _ in range(100000)],))
    return tests


def gen_median(rng):
    tests = [([rng.randint(-20, 20) for _ in range(rng.randint(1, 15))],) for _ in range(12)]
    tests.append(([rng.randint(-10000, 10000) for _ in range(100000)],))
    return tests


PROBLEMS = [
    {
        'id': 'P4-1', 'level': '하', 'title': '트리 순회', 'func': 'traversals', 'seed': 401,
        'statement': """
이진 트리의 정보가 `[노드, 왼쪽 자식, 오른쪽 자식]` 목록 `edges`로 주어진다. 자식이 없으면 `'.'`이다.
루트는 항상 `'A'`이다. 전위, 중위, 후위 순회 결과를 문자열 세 개의 리스트 `[전위, 중위, 후위]`로 반환하라.
""",
        'source': '백준 1991 트리 순회',
        'stub': """
def traversals(edges):
    tree = {}          # tree['A'] = ('B', 'C') 처럼 저장해 두면 편하다
    # 여기에 코드를 작성하세요
    pass
""",
        'solution': """
def traversals(edges):
    tree = {node: (left, right) for node, left, right in edges}
    pre, ino, post = [], [], []

    def visit(node):
        if node == '.':
            return
        left, right = tree[node]
        pre.append(node)          # 전위: 내려가기 전에
        visit(left)
        ino.append(node)          # 중위: 왼쪽을 다녀온 뒤
        visit(right)
        post.append(node)         # 후위: 양쪽을 모두 다녀온 뒤

    visit('A')
    return [''.join(pre), ''.join(ino), ''.join(post)]
""",
        'explanation': """
세 순회는 '노드를 기록하는 시점'만 다르다. 한 번의 순환 안에서 기록 위치를 세 군데로 나누면 세 결과를 동시에 얻는다.
딕셔너리로 노드 이름에서 자식으로 바로 갈 수 있게 만드는 것이 입력 처리의 핵심이다. O(N)이다.
""",
        'examples': [(([['A', 'B', 'C'], ['B', 'D', '.'], ['C', 'E', 'F'], ['E', '.', '.'], ['F', '.', 'G'],
                        ['D', '.', '.'], ['G', '.', '.']],), ['ABDCEFG', 'DBAECFG', 'DBEGFCA'])],
        'gen': gen_traversals,
    },
    {
        'id': 'P4-2', 'level': '하', 'title': '최소 힙인지 확인하기', 'func': 'is_min_heap', 'seed': 402,
        'statement': """
리스트 `values`를 0번 인덱스부터 저장한 완전 이진 트리로 본다(인덱스 i의 자식은 2i+1, 2i+2).
모든 부모가 자식보다 작거나 같으면 `True`, 아니면 `False`를 반환하라. 빈 리스트는 `True`이다.
""",
        'stub': """
def is_min_heap(values):
    # 여기에 코드를 작성하세요
    pass
""",
        'solution': """
def is_min_heap(values):
    for child in range(1, len(values)):
        parent = (child - 1) // 2          # 0번부터 저장할 때의 부모
        if values[parent] > values[child]:
            return False
    return True
""",
        'explanation': """
모든 자식에 대해 부모와 비교하면 된다. 0번부터 저장할 때 부모는 (i-1)//2이고, 1번부터 저장하면 i//2이다.
교재(1번부터)와 heapq(0번부터)의 인덱스 차이를 확실히 구분하자.
""",
        'examples': [(([1, 3, 2, 7, 4],), True), (([1, 3, 2, 0],), False), (([],), True)],
        'gen': gen_is_heap,
    },
    {
        'id': 'P4-3', 'level': '중', 'title': '최소 힙 명령 처리', 'func': 'heap_commands', 'seed': 403,
        'statement': """
정수 명령 리스트 `commands`를 차례로 처리한다. 양수 x이면 힙에 x를 넣고, 0이면 가장 작은 값을 꺼내 출력한다.
힙이 비어 있을 때 0이 오면 0을 출력한다. 출력한 값들의 리스트를 반환하라. (명령 수 <= 200,000)
""",
        'source': '백준 1927 최소 힙',
        'stub': """
import heapq

def heap_commands(commands):
    heap, output = [], []
    # 여기에 코드를 작성하세요
    return output
""",
        'solution': """
import heapq

def heap_commands(commands):
    heap, output = [], []
    for command in commands:
        if command > 0:
            heapq.heappush(heap, command)
        elif heap:
            output.append(heapq.heappop(heap))
        else:
            output.append(0)
    return output
""",
        'explanation': """
`heapq`의 push와 pop은 O(log N)이므로 전체 O(N log N)이다. 매번 `min()`과 `remove()`로 처리하면 O(N^2)가 되어 시간 초과가 난다.
교재의 BHeap 클래스로 직접 구현해서 제출해 보는 것도 좋은 연습이다.
""",
        'examples': [(([0, 12345678, 1, 2, 0, 0, 0, 0, 32],), [0, 1, 2, 12345678, 0])],
        'gen': gen_heap_ops,
    },
    {
        'id': 'P4-4', 'level': '중', 'title': '카드 묶음 합치기', 'func': 'min_merge_cost', 'seed': 404,
        'statement': """
카드 묶음들의 장수가 리스트 `piles`로 주어진다. 두 묶음(A장, B장)을 합치려면 A + B번 비교해야 한다.
묶음을 두 개씩 계속 합쳐 하나로 만들 때 필요한 비교 횟수의 최솟값을 반환하라. 묶음이 하나이면 0이다.
""",
        'source': '백준 1715 카드 정렬하기',
        'stub': """
import heapq

def min_merge_cost(piles):
    # 매번 어떤 두 묶음을 합치는 것이 좋을까?
    pass
""",
        'solution': """
import heapq

def min_merge_cost(piles):
    heap = list(piles)
    heapq.heapify(heap)
    total = 0
    while len(heap) > 1:
        first = heapq.heappop(heap)        # 가장 작은 묶음
        second = heapq.heappop(heap)       # 두 번째로 작은 묶음
        total += first + second
        heapq.heappush(heap, first + second)
    return total
""",
        'explanation': """
먼저 합친 묶음은 이후 합칠 때마다 비용에 다시 더해진다. 그래서 작은 묶음일수록 먼저 합쳐야 한다(그리디).
이것은 허프만 코드를 만드는 방법과 정확히 같다. 정렬만 한 번 하고 앞에서부터 더하면
합쳐진 묶음이 다른 묶음보다 커질 수 있으므로 틀린다. 반드시 힙을 써야 한다.
""",
        'examples': [(([10, 20, 40],), 100), (([5],), 0), (([1, 1, 1, 1],), 8)],
        'gen': gen_merge,
    },
    {
        'id': 'P4-5', 'level': '상', 'title': '가운데를 말해요', 'func': 'running_median', 'seed': 405,
        'statement': """
정수가 하나씩 들어온다. 수가 들어올 때마다 지금까지 들어온 수의 중앙값을 기록하라.
들어온 수가 짝수 개이면 가운데 두 수 중 **작은 수**를 기록한다. 기록 리스트를 반환하라. (수의 개수 <= 100,000)
""",
        'source': '백준 1655 가운데를 말해요',
        'stub': """
import heapq

def running_median(stream):
    # 작은 절반은 최대 힙, 큰 절반은 최소 힙으로 관리해 보세요
    pass
""",
        'solution': """
import heapq

def running_median(stream):
    lower, upper = [], []          # lower: 최대 힙(부호를 바꿔 저장), upper: 최소 힙
    medians = []
    for value in stream:
        if len(lower) == len(upper):
            heapq.heappush(lower, -value)     # 개수가 같으면 왼쪽에
        else:
            heapq.heappush(upper, value)
        if upper and -lower[0] > upper[0]:    # 왼쪽 최댓값 > 오른쪽 최솟값이면 교환
            left_top = -heapq.heappop(lower)
            right_top = heapq.heappop(upper)
            heapq.heappush(lower, -right_top)
            heapq.heappush(upper, left_top)
        medians.append(-lower[0])             # 왼쪽 힙의 최댓값이 중앙값
    return medians
""",
        'explanation': """
작은 절반을 최대 힙에, 큰 절반을 최소 힙에 넣고 개수를 '왼쪽 = 오른쪽' 또는 '왼쪽 = 오른쪽 + 1'로 유지한다.
그러면 왼쪽 힙의 top이 항상 중앙값이다. 수 하나마다 O(log N)이므로 전체 O(N log N)이다.
매번 정렬하면 O(N^2 log N)이 되어 시간 초과가 난다.
""",
        'examples': [(([1, 5, 2, 10, -99, 7, 5],), [1, 1, 2, 2, 2, 2, 5])],
        'gen': gen_median,
    },
]
