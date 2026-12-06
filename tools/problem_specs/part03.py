PART = {'no': 3, 'title': '스택과 큐', 'slug': 'part03_stack_queue',
        'page': 'pages/04-part03-stack-queue.md'}

RECAP = """
- **스택(Stack)**: LIFO. `push`(append), `pop`(pop), `peek`(`[-1]`) 모두 O(1). 리스트의 **끝**을 top으로 쓴다.
- **큐(Queue)**: FIFO. 파이썬에서는 `collections.deque`의 `append`, `popleft`를 쓴다(O(1)). `list.pop(0)`은 O(N)이다.
- **데크(Deque)**: 양쪽 끝 삽입/삭제가 모두 O(1). `rotate(k)`로 원형 회전도 할 수 있다.
- 스택의 응용: 괄호 검사, 후위 표기식 계산, 함수 호출(콜 스택), DFS, 되돌리기(Undo)
- 큐의 응용: BFS, 작업 대기열, 프린터 스풀러
- 대회 기법: **단조 스택(monotonic stack)** - 각 원소의 '다음 큰 수', 히스토그램 최대 직사각형을 O(N)에
"""

QUIZ = [
    {'q': '빈 스택에 1, 2, 3 을 차례로 push 한 뒤 pop 을 두 번 하면 마지막으로 꺼낸 값은?',
     'options': ['1', '2', '3', '스택이 비어 있다'], 'answer': 'B',
     'explain': '3, 2 순서로 꺼내진다. 두 번째로 꺼낸 값은 2.'},
    {'q': '파이썬에서 큐를 구현할 때 가장 알맞은 것은?',
     'options': ['list 의 append 와 pop(0)', 'collections.deque 의 append 와 popleft',
                 'list 의 insert(0, x) 와 pop()', 'dict'], 'answer': 'B',
     'explain': 'deque 는 양 끝 연산이 O(1). list.pop(0), insert(0, x) 는 O(N).'},
    {'q': '중위 표기식 (3 + 4) * 2 를 후위 표기식으로 바꾸면?',
     'options': ['3 4 2 * +', '3 4 + 2 *', '* + 3 4 2', '3 + 4 2 *'], 'answer': 'B',
     'explain': '괄호 안을 먼저 계산하므로 3 4 + 가 먼저, 그 결과에 2 를 곱한다.'},
    {'q': '후위 표기식 5 1 2 + 4 * + 3 - 의 값은?',
     'options': ['14', '12', '17', '10'], 'answer': 'A',
     'explain': '1 2 + = 3, 3 4 * = 12, 5 12 + = 17, 17 3 - = 14.'},
    {'q': '너비 우선 탐색(BFS)과 깊이 우선 탐색(DFS)에 주로 쓰는 자료구조를 순서대로 고르면?',
     'options': ['스택, 큐', '큐, 스택', '힙, 큐', '큐, 해시'], 'answer': 'B',
     'explain': 'BFS 는 가까운 것부터 처리하므로 큐, DFS 는 가장 최근 것부터 처리하므로 스택(또는 재귀).'},
]


def gen_vps(rng):
    tests = []
    for _ in range(14):
        text = ''.join(rng.choice('()') for _ in range(rng.randint(1, 20)))
        tests.append((text,))
    tests.append(('(' * 50000 + ')' * 50000,))
    return tests


def gen_stack_sequence(rng):
    tests = []
    for _ in range(12):
        size = rng.randint(1, 10)
        values = list(range(1, size + 1))
        rng.shuffle(values)
        tests.append((values,))
    big = list(range(1, 50001))
    tests.append((big[::-1],))
    return tests


def gen_postfix(rng):
    tests = []
    for _ in range(12):
        stack_size, tokens = 0, []
        for _ in range(rng.randint(1, 8)):
            tokens.append(str(rng.randint(0, 9)))
            stack_size += 1
            while stack_size >= 2 and rng.random() < 0.5:
                tokens.append(rng.choice('+-*'))
                stack_size -= 1
        while stack_size >= 2:
            tokens.append(rng.choice('+-*'))
            stack_size -= 1
        tests.append((tokens,))
    return tests


def gen_card(rng):
    return [(rng.randint(1, 100),) for _ in range(10)] + [(1,), (2,), (500000,)]


def gen_next_greater(rng):
    tests = [([rng.randint(1, 10) for _ in range(rng.randint(1, 15))],) for _ in range(12)]
    tests.append((list(range(100000, 0, -1)),))
    tests.append(([rng.randint(1, 10**6) for _ in range(100000)],))
    return tests


def gen_histogram(rng):
    tests = [([rng.randint(0, 10) for _ in range(rng.randint(1, 15))],) for _ in range(12)]
    tests.append(([rng.randint(0, 10**9) for _ in range(100000)],))
    tests.append((list(range(1, 100001)),))
    return tests


PROBLEMS = [
    {
        'id': 'P3-1', 'level': '하', 'title': '올바른 괄호 문자열', 'func': 'is_vps', 'seed': 301,
        'statement': """
'('와 ')'로만 이루어진 문자열 `text`가 올바른 괄호 문자열이면 `'YES'`, 아니면 `'NO'`를 반환하라.
올바른 괄호 문자열은 모든 여는 괄호가 그보다 뒤에 있는 닫는 괄호와 하나씩 짝을 이루는 문자열이다.
""",
        'source': '백준 9012 괄호',
        'stub': """
def is_vps(text):
    stack = []
    # 여기에 코드를 작성하세요
    pass
""",
        'solution': """
def is_vps(text):
    stack = []
    for char in text:
        if char == '(':
            stack.append(char)
        else:
            if not stack:           # 짝이 될 여는 괄호가 없다
                return 'NO'
            stack.pop()
    return 'YES' if not stack else 'NO'
""",
        'explanation': """
여는 괄호는 push하고 닫는 괄호가 나오면 pop한다. pop할 것이 없거나 끝났을 때 스택이 남아 있으면 올바르지 않다.
괄호가 한 종류뿐이면 스택 대신 '열린 괄호 개수'를 세는 정수 하나로도 풀 수 있다. 개수가 음수가 되면 실패이다.
""",
        'examples': [(('(())()',), 'YES'), (('(()',), 'NO'), (('())(()',), 'NO')],
        'gen': gen_vps,
    },
    {
        'id': 'P3-2', 'level': '중', 'title': '스택 수열', 'func': 'stack_sequence', 'seed': 302,
        'statement': """
1부터 N까지의 수를 **오름차순으로** 스택에 push할 수 있고, 아무 때나 pop할 수 있다. pop한 순서대로 적으면 수열이 만들어진다.
수열 `target`(1부터 N까지 수의 순열)을 만들 수 있으면 push는 `'+'`, pop은 `'-'`로 적은 연산 순서를 리스트로 반환하고,
만들 수 없으면 `['NO']`를 반환하라.
""",
        'source': '백준 1874 스택 수열',
        'stub': """
def stack_sequence(target):
    # 여기에 코드를 작성하세요
    pass
""",
        'solution': """
def stack_sequence(target):
    stack, ops = [], []
    next_push = 1                       # 다음에 push 할 수
    for value in target:
        while next_push <= value:       # value 가 나올 때까지 push
            stack.append(next_push)
            ops.append('+')
            next_push += 1
        if stack[-1] != value:          # top 이 value 가 아니면 만들 수 없다
            return ['NO']
        stack.pop()
        ops.append('-')
    return ops
""",
        'explanation': """
필요한 수가 나올 때까지 push한 뒤 top이 그 수인지 확인한다. top이 다르면 그 수는 더 아래에 깔려 있어서 꺼낼 수 없다.
각 수는 한 번씩 push되고 pop되므로 O(N)이다.
""",
        'examples': [(([4, 3, 6, 8, 7, 5, 2, 1],), ['+', '+', '+', '+', '-', '-', '+', '+', '-', '+', '+', '-', '-', '-', '-', '-']),
                     (([1, 2, 5, 3, 4],), ['NO'])],
        'gen': gen_stack_sequence,
    },
    {
        'id': 'P3-3', 'level': '중', 'title': '후위 표기식 계산', 'func': 'eval_postfix', 'seed': 303,
        'statement': """
한 자리 정수와 연산자 `+`, `-`, `*`로 이루어진 후위 표기식이 토큰 리스트 `tokens`로 주어진다. 계산 결과(정수)를 반환하라.
`eval()` 함수는 쓰지 말자.
""",
        'stub': """
def eval_postfix(tokens):
    stack = []
    # 여기에 코드를 작성하세요
    pass
""",
        'solution': """
def eval_postfix(tokens):
    stack = []
    for token in tokens:
        if token in '+-*':
            right = stack.pop()       # 나중에 넣은 것이 오른쪽 피연산자
            left = stack.pop()
            if token == '+':
                stack.append(left + right)
            elif token == '-':
                stack.append(left - right)
            else:
                stack.append(left * right)
        else:
            stack.append(int(token))
    return stack.pop()
""",
        'explanation': """
피연산자는 push하고, 연산자를 만나면 두 개를 pop해서 계산한 뒤 결과를 다시 push한다.
**pop 순서**에 주의한다. 먼저 나오는 것이 오른쪽 피연산자이다. `-`에서 순서를 바꾸면 부호가 반대가 된다.
""",
        'examples': [((['3', '4', '+', '2', '*'],), 14), ((['5', '1', '2', '+', '4', '*', '+', '3', '-'],), 14), ((['7'],), 7)],
        'gen': gen_postfix,
    },
    {
        'id': 'P3-4', 'level': '중', 'title': '카드 버리기', 'func': 'last_card', 'seed': 304,
        'statement': """
1번부터 N번까지 카드가 순서대로 쌓여 있다(1번이 맨 위). 카드가 한 장 남을 때까지
'맨 위 카드를 버리고, 그다음 맨 위 카드를 맨 아래로 옮긴다'를 반복한다. 마지막에 남는 카드 번호를 반환하라. (N <= 500,000)
""",
        'source': '백준 2164 카드2',
        'stub': """
def last_card(count):
    # collections.deque 를 사용해 보세요
    pass
""",
        'solution': """
from collections import deque

def last_card(count):
    cards = deque(range(1, count + 1))
    while len(cards) > 1:
        cards.popleft()                  # 맨 위 카드 버리기
        cards.append(cards.popleft())    # 그다음 카드를 맨 아래로
    return cards[0]
""",
        'explanation': """
큐를 그대로 시뮬레이션하면 된다. deque를 쓰면 한 번의 반복이 O(1)이므로 전체 O(N)이다.
`list.pop(0)`을 쓰면 O(N^2)이 되어 N = 500,000에서 시간 초과가 난다. 이 문제의 핵심이 바로 이 점이다.
""",
        'examples': [((6,), 4), ((1,), 1), ((4,), 4)],
        'gen': gen_card,
    },
    {
        'id': 'P3-5', 'level': '상', 'title': '오큰수 (다음 큰 수)', 'func': 'next_greater', 'seed': 305,
        'statement': """
리스트 `values`의 각 원소에 대해, 오른쪽에 있으면서 그 원소보다 큰 수 중 **가장 왼쪽**에 있는 수를 구하라. 없으면 -1이다.
결과 리스트를 반환하라. (길이 <= 100,000이므로 O(N^2)로는 시간이 부족하다)
""",
        'source': '백준 17298 오큰수',
        'stub': """
def next_greater(values):
    # 아직 답을 찾지 못한 원소의 '인덱스'를 스택에 쌓아 보세요
    pass
""",
        'solution': """
def next_greater(values):
    answer = [-1] * len(values)
    waiting = []                                  # 답을 기다리는 인덱스들 (값이 줄어드는 순서)
    for index, value in enumerate(values):
        while waiting and values[waiting[-1]] < value:
            answer[waiting.pop()] = value         # value 가 그들의 오큰수
        waiting.append(index)
    return answer
""",
        'explanation': """
단조 스택(monotonic stack) 기법이다. 스택에는 아직 오큰수를 찾지 못한 원소가 값이 줄어드는 순서로 쌓인다.
새 값이 top보다 크면 top의 답이 정해지므로 pop한다. 각 인덱스는 한 번 push되고 많아야 한 번 pop되므로 전체 O(N)이다.
""",
        'examples': [(([3, 5, 2, 7],), [5, 7, 7, -1]), (([9, 5, 4, 8],), [-1, 8, 8, -1])],
        'gen': gen_next_greater,
    },
    {
        'id': 'P3-6', 'level': '상', 'title': '히스토그램에서 가장 큰 직사각형', 'func': 'largest_rectangle', 'seed': 306,
        'statement': """
너비가 1인 막대들의 높이가 리스트 `heights`로 주어진다. 히스토그램 안에 그릴 수 있는 가장 큰 직사각형의 넓이를 반환하라.
(길이 <= 100,000, 높이 <= 10^9)
""",
        'source': '백준 6549 히스토그램에서 가장 큰 직사각형',
        'stub': """
def largest_rectangle(heights):
    # 높이가 증가하는 순서로 인덱스를 스택에 유지해 보세요
    pass
""",
        'solution': """
def largest_rectangle(heights):
    stack = []                                   # 높이가 증가하는 순서의 인덱스
    best = 0
    extended = heights + [0]                     # 마지막에 높이 0 막대를 넣어 스택을 모두 비운다
    for index, height in enumerate(extended):
        while stack and extended[stack[-1]] >= height:
            top = stack.pop()
            left = stack[-1] + 1 if stack else 0     # top 막대가 왼쪽으로 뻗을 수 있는 끝
            best = max(best, extended[top] * (index - left))
        stack.append(index)
    return best
""",
        'explanation': """
각 막대를 '높이로 쓰는' 가장 넓은 직사각형은 왼쪽과 오른쪽에서 처음 만나는 더 낮은 막대 사이의 구간이다.
스택을 증가 순서로 유지하면 pop되는 순간 오른쪽 경계(현재 index)와 왼쪽 경계(스택의 다음 원소)가 함께 정해진다.
전체 O(N)이다. 분할 정복이나 세그먼트 트리로도 풀 수 있지만 스택 풀이가 가장 짧다.
""",
        'examples': [(([2, 1, 4, 5, 1, 3, 3],), 8), (([1000, 1000, 1000, 1000],), 4000), (([0],), 0)],
        'gen': gen_histogram,
    },
]
