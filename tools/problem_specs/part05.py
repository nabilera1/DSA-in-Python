PART = {'no': 5, 'title': '탐색 트리', 'slug': 'part05_search_tree',
        'page': 'pages/06-part05-search-tree.md'}

RECAP = """
- **이진 탐색**: 정렬된 리스트에서 범위를 절반씩 줄인다. O(log N). `bisect_left`(이상 첫 위치), `bisect_right`(초과 첫 위치)
- **이진 탐색 트리(BST)**: 왼쪽 < 노드 < 오른쪽. 탐색/삽입/삭제 모두 O(높이). 정렬된 순서로 넣으면 높이가 N이 되어 O(N)
- 삭제의 세 경우: 자식 0개(그냥 삭제), 1개(자식이 대신), 2개(중위 후속자 = 오른쪽 서브트리의 최솟값으로 대체)
- **AVL 트리**: 모든 노드의 |왼쪽 높이 - 오른쪽 높이| <= 1. LL, RR, LR, RL 네 가지 회전으로 균형 유지. 높이 O(log N)
- **2-3 트리, 레드-블랙 트리, B-트리**: 균형 탐색 트리의 다른 형태. B-트리는 데이터베이스와 파일 시스템의 인덱스에 쓰인다
- 대회 기법: **매개변수 탐색** - "조건을 만족하는 최댓값"을 이진 탐색으로 찾기
"""

QUIZ = [
    {'q': '원소 100만 개가 정렬된 리스트에서 이진 탐색의 최대 비교 횟수에 가장 가까운 것은?',
     'options': ['10', '20', '1000', '500000'], 'answer': 'B', 'explain': 'log2(1,000,000)은 약 19.9 이다.'},
    {'q': '키 1, 2, 3, 4, 5 를 이 순서대로 빈 BST 에 넣으면 트리의 높이(노드 수 기준)는?',
     'options': ['3', '4', '5', '2'], 'answer': 'C',
     'explain': '모두 오른쪽 자식으로만 붙어 한 줄짜리 트리가 된다. 이것이 BST 의 최악의 경우이다.'},
    {'q': 'BST 에서 자식이 두 개인 노드를 삭제할 때 그 자리를 대신할 수 있는 노드는?',
     'options': ['루트', '왼쪽 자식', '오른쪽 서브트리의 최솟값 노드', '아무 리프 노드'], 'answer': 'C',
     'explain': '중위 후속자. 왼쪽 서브트리의 최댓값(중위 선행자)도 가능하다.'},
    {'q': 'AVL 트리에 10, 20, 30 을 차례로 넣을 때 필요한 회전은?',
     'options': ['오른쪽 회전(LL)', '왼쪽 회전(RR)', 'LR 이중 회전', '회전 필요 없음'], 'answer': 'B',
     'explain': '오른쪽으로만 치우쳤으므로(RR) 10 을 기준으로 왼쪽 회전하면 20 이 루트가 된다.'},
    {'q': '데이터베이스 인덱스에 B-트리를 많이 쓰는 가장 큰 이유는?',
     'options': ['구현이 가장 쉬워서', '노드 하나에 많은 키를 담아 디스크 읽기 횟수를 줄이기 위해',
                 '해시보다 항상 빨라서', '정렬이 필요 없어서'], 'answer': 'B',
     'explain': '디스크는 한 번 읽을 때 큰 블록을 가져온다. 노드가 크고 트리가 낮으면 읽기 횟수가 줄어든다.'},
]


def gen_search(rng):
    tests = []
    for _ in range(12):
        values = sorted(set(rng.randint(-50, 50) for _ in range(rng.randint(0, 20))))
        tests.append((values, rng.randint(-55, 55)))
    tests.append((list(range(0, 2000000, 2)), 1999998))
    return tests


def gen_count(rng):
    tests = []
    for _ in range(10):
        cards = [rng.randint(-10, 10) for _ in range(rng.randint(1, 20))]
        queries = [rng.randint(-12, 12) for _ in range(rng.randint(1, 10))]
        tests.append((cards, queries))
    cards = [rng.randint(-10**7, 10**7) for _ in range(100000)]
    queries = [rng.choice(cards) for _ in range(100000)]
    tests.append((cards, queries))
    return tests


def gen_bst_post(rng):
    tests = []
    for size in [1, 2, 3, 5, 8, 12, 20, 30, 50, 100]:
        keys = rng.sample(range(1, 1000), size)
        tests.append((keys,))
    tests.append((list(range(1, 3001)),))
    return tests


def gen_cut(rng):
    tests = []
    for _ in range(12):
        heights = [rng.randint(1, 50) for _ in range(rng.randint(1, 15))]
        need = rng.randint(1, sum(heights))
        tests.append((heights, need))
    heights = [rng.randint(1, 10**9) for _ in range(100000)]
    tests.append((heights, sum(heights) // 3))
    return tests


def gen_avl(rng):
    tests = [(rng.sample(range(1, 200), rng.randint(1, 25)),) for _ in range(12)]
    tests.append((list(range(1, 20001)),))
    return tests


PROBLEMS = [
    {
        'id': 'P5-1', 'level': '하', 'title': '이진 탐색 구현', 'func': 'binary_search', 'seed': 501,
        'statement': """
오름차순으로 정렬되어 있고 중복이 없는 리스트 `values`에서 `target`의 인덱스를 반환하라. 없으면 -1을 반환한다.
`in`, `index()`, `bisect` 없이 반복문으로 구현하라.
""",
        'stub': """
def binary_search(values, target):
    low, high = 0, len(values) - 1
    # 여기에 코드를 작성하세요
    pass
""",
        'solution': """
def binary_search(values, target):
    low, high = 0, len(values) - 1
    while low <= high:                    # 닫힌 구간 [low, high]
        mid = (low + high) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1                 # 오른쪽 절반으로
        else:
            high = mid - 1                # 왼쪽 절반으로
    return -1
""",
        'explanation': """
닫힌 구간 [low, high]를 쓸 때는 `while low <= high`, `low = mid + 1`, `high = mid - 1`을 한 묶음으로 기억한다.
구간 표현을 섞으면 무한 루프나 경계 오류가 생긴다. 시간 O(log N)이다.
""",
        'examples': [(([1, 3, 5, 7, 9], 7), 3), (([1, 3, 5, 7, 9], 4), -1), (([], 1), -1)],
        'gen': gen_search,
    },
    {
        'id': 'P5-2', 'level': '중', 'title': '숫자 카드 개수 세기', 'func': 'count_cards', 'seed': 502,
        'statement': """
카드에 적힌 정수 리스트 `cards`와 질문 리스트 `queries`가 주어진다. 각 질문의 수가 적힌 카드가 몇 장인지를 리스트로 반환하라.
(카드와 질문 모두 최대 100,000개) 정렬 + 이진 탐색으로 풀어 보고, 딕셔너리로도 풀어 보자.
""",
        'source': '백준 10816 숫자 카드 2',
        'stub': """
import bisect

def count_cards(cards, queries):
    # 여기에 코드를 작성하세요
    pass
""",
        'solution': """
import bisect

def count_cards(cards, queries):
    ordered = sorted(cards)
    answer = []
    for query in queries:
        left = bisect.bisect_left(ordered, query)     # query 이상인 첫 위치
        right = bisect.bisect_right(ordered, query)   # query 초과인 첫 위치
        answer.append(right - left)
    return answer
""",
        'explanation': """
정렬된 리스트에서 같은 값은 연속해서 놓인다. 그 구간의 시작(lower bound)과 끝(upper bound)을 이진 탐색으로 찾으면
개수는 두 위치의 차이이다. 정렬 O(N log N)에 질문마다 O(log N)이 든다.
`collections.Counter`로 세면 평균 O(N + M)이다. 질문마다 `cards.count(query)`를 쓰면 O(NM)이라 시간 초과가 난다.
""",
        'examples': [(([6, 3, 2, 10, 10, 10, -10, -10, 7, 3], [10, 9, -5, 2, 3, 4, 5, -10]), [3, 0, 0, 1, 2, 0, 0, 2])],
        'gen': gen_count,
    },
    {
        'id': 'P5-3', 'level': '중', 'title': '이진 탐색 트리의 후위 순회', 'func': 'bst_postorder', 'seed': 503,
        'statement': """
서로 다른 정수 `keys`를 주어진 순서대로 빈 이진 탐색 트리에 삽입한다. 완성된 트리를 후위 순회한 결과를 리스트로 반환하라.
(키가 정렬된 순서로 들어오면 트리가 한쪽으로 치우친다. 키는 최대 3,000개)
""",
        'source': '백준 5639 이진 검색 트리 (응용)',
        'stub': """
def bst_postorder(keys):
    # 노드를 dict 나 클래스로 표현해 보세요. 재귀 깊이에 주의!
    pass
""",
        'solution': """
def bst_postorder(keys):
    left, right = {}, {}              # left[key] = 왼쪽 자식 키
    root = keys[0]
    for key in keys[1:]:
        node = root
        while True:                   # 반복문으로 삽입 위치를 찾는다
            side = left if key < node else right
            if node in side:
                node = side[node]
            else:
                side[node] = key
                break
    result, stack = [], [(root, False)]
    while stack:                      # 반복문으로 후위 순회 (재귀 깊이 문제 회피)
        node, expanded = stack.pop()
        if expanded:
            result.append(node)
            continue
        stack.append((node, True))
        if node in right:
            stack.append((right[node], False))
        if node in left:
            stack.append((left[node], False))
    return result
""",
        'explanation': """
정렬된 키 3,000개를 넣으면 트리 높이가 3,000이 된다. 재귀로 순회하면 파이썬 기본 재귀 한도(약 1,000)를 넘으므로
삽입과 순회를 모두 반복문으로 작성했다. 높이가 N인 최악의 경우 삽입만으로 O(N^2), 약 450만 번의 비교가 필요하다.
키가 10만 개라면 50억 번이 되어 사실상 끝나지 않는다. 이 문제를 풀어 보면 균형 트리(AVL)가 왜 필요한지 몸으로 느낄 수 있다.
스택에 (노드, 확장 여부)를 넣는 방식은 재귀를 반복문으로 바꾸는 표준 기법이다.
""",
        'examples': [(([50, 30, 24, 5, 28, 45, 98, 52, 60],), [5, 28, 24, 45, 30, 60, 52, 98, 50])],
        'gen': gen_bst_post,
        'time_limit': 10,
    },
    {
        'id': 'P5-4', 'level': '중', 'title': '나무 자르기 (매개변수 탐색)', 'func': 'max_cut_height', 'seed': 504,
        'statement': """
나무들의 높이 `heights`가 주어진다. 절단기 높이를 H로 정하면 H보다 높은 나무는 H 위의 부분이 잘려 나온다.
잘려 나온 길이의 합이 `need` 이상이 되는 H의 최댓값을 반환하라. (나무 <= 100,000그루, 높이 <= 10^9)
""",
        'source': '백준 2805 나무 자르기',
        'stub': """
def max_cut_height(heights, need):
    # H 를 0 부터 하나씩 올려 보면 너무 느리다. 이진 탐색으로!
    pass
""",
        'solution': """
def max_cut_height(heights, need):
    low, high = 0, max(heights)
    answer = 0
    while low <= high:
        mid = (low + high) // 2
        gained = sum(height - mid for height in heights if height > mid)
        if gained >= need:            # 충분하다 -> 더 높여도 되는지 본다
            answer = mid
            low = mid + 1
        else:                         # 부족하다 -> 낮춰야 한다
            high = mid - 1
    return answer
""",
        'explanation': """
H가 낮을수록 얻는 나무가 많아지는 **단조성**이 있으므로 "조건을 만족하는 가장 큰 H"를 이진 탐색으로 찾을 수 있다.
이것을 매개변수 탐색(parametric search)이라 한다. 확인 한 번에 O(N)이고 log(10^9), 약 30번 반복하므로 O(N log M)이다.
""",
        'examples': [(([20, 15, 10, 17], 7), 15), (([4, 42, 40, 26, 46], 20), 36)],
        'gen': gen_cut,
        'time_limit': 5,
    },
    {
        'id': 'P5-5', 'level': '상', 'title': 'AVL 트리 직접 구현하기', 'func': 'avl_preorder', 'seed': 505,
        'statement': """
서로 다른 정수 `keys`를 차례로 빈 **AVL 트리**에 삽입한 뒤, 트리를 전위 순회한 결과와 트리의 높이(노드 수 기준)를
`[전위 순회 리스트, 높이]`로 반환하라. 교재의 회전 규칙(LL, RR, LR, RL)을 그대로 따른다.
""",
        'stub': """
def avl_preorder(keys):
    # Node 클래스(key, left, right, height)와 rotate_left, rotate_right, balance 를 구현해 보세요
    pass
""",
        'solution': """
def avl_preorder(keys):
    class Node:
        def __init__(self, key):
            self.key, self.left, self.right, self.height = key, None, None, 1

    def height(node):
        return node.height if node else 0

    def update(node):
        node.height = max(height(node.left), height(node.right)) + 1

    def bf(node):
        return height(node.left) - height(node.right)

    def rotate_right(node):
        pivot = node.left
        node.left, pivot.right = pivot.right, node
        update(node)
        update(pivot)
        return pivot

    def rotate_left(node):
        pivot = node.right
        node.right, pivot.left = pivot.left, node
        update(node)
        update(pivot)
        return pivot

    def insert(node, key):
        if node is None:
            return Node(key)
        if key < node.key:
            node.left = insert(node.left, key)
        else:
            node.right = insert(node.right, key)
        update(node)
        if bf(node) > 1:
            if bf(node.left) < 0:
                node.left = rotate_left(node.left)     # LR
            return rotate_right(node)                  # LL
        if bf(node) < -1:
            if bf(node.right) > 0:
                node.right = rotate_right(node.right)  # RL
            return rotate_left(node)                   # RR
        return node

    root = None
    for key in keys:
        root = insert(root, key)
    order, stack = [], [root]
    while stack:
        node = stack.pop()
        if node:
            order.append(node.key)
            stack.append(node.right)
            stack.append(node.left)
    return [order, height(root)]
""",
        'explanation': """
삽입한 뒤 순환에서 돌아오는 길에 각 노드의 높이를 갱신하고 균형 인수가 2 또는 -2이면 회전한다.
정렬된 키 20,000개를 넣어도 AVL 트리의 높이는 15에 불과하다. 그래서 재귀 깊이와 시간 모두 문제가 없다.
P5-3에서 한쪽으로 치우친 BST와 비교해 보자. 같은 입력인데 높이가 20,000에서 15로 줄어든다.
""",
        'examples': [(([10, 20, 30],), [[20, 10, 30], 2]), (([30, 10, 20],), [[20, 10, 30], 2]),
                     (([75, 80, 85, 20, 10, 50, 30, 40, 70, 90],), [[75, 40, 20, 10, 30, 50, 70, 85, 80, 90], 4])],
        'gen': gen_avl,
        'time_limit': 5,
    },
]
