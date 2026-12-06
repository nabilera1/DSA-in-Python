PART = {'no': 6, 'title': '해시 테이블', 'slug': 'part06_hash',
        'page': 'pages/07-part06-hash.md'}

RECAP = """
- **해시 테이블**: 키를 해시 함수로 주소(인덱스)로 바꿔 저장한다. 평균 O(1)에 삽입, 탐색, 삭제를 할 수 있다.
- **해시 함수**: 나눗셈 방법 `key % M`(M은 소수가 좋다), 곱셈 방법, 문자열은 다항식 해시를 쓴다.
- **충돌 해결**
  - 개방 주소 방식: 선형 조사(1차 군집화), 이차 조사(2차 군집화), 랜덤 조사, 이중 해싱
  - 폐쇄 주소 방식: 체이닝(각 칸이 연결 리스트)
- 개방 주소 방식에서 삭제할 때는 빈칸이 아니라 **삭제 표시**를 남겨야 탐색이 끊기지 않는다.
- **적재율** alpha = N/M. 커질수록 충돌이 늘어난다. 일정 수준을 넘으면 테이블을 키우고 모든 키를 다시 넣는다(rehashing).
- 파이썬 `dict`, `set`이 해시 테이블이다. 대회에서는 **'x in set'(평균 O(1))과 'x in list'(O(N))의 차이**가 시간 초과를 가른다.
"""

QUIZ = [
    {'q': '해시 함수 h(key) = key % 13 을 쓸 때 키 50 의 해시값은?',
     'options': ['11', '10', '12', '3'], 'answer': 'A', 'explain': '50 = 13 * 3 + 11'},
    {'q': '선형 조사(linear probing)에서 연속된 칸이 뭉쳐 탐색이 점점 길어지는 현상은?',
     'options': ['2차 군집화', '1차 군집화', '오버플로', '재해싱'], 'answer': 'B',
     'explain': '선형 조사는 1차 군집화, 이차 조사와 랜덤 조사는 2차 군집화를 일으킨다.'},
    {'q': '개방 주소 방식에서 키를 삭제할 때 그 칸을 단순히 None 으로 비우면 생기는 문제는?',
     'options': ['메모리가 늘어난다', '그 뒤로 밀려 저장된 키를 찾지 못할 수 있다',
                 '해시 함수가 바뀐다', '아무 문제 없다'], 'answer': 'B',
     'explain': '탐색은 빈칸에서 멈추므로, 중간이 비면 그 뒤의 키에 도달하지 못한다. 그래서 삭제 표시를 남긴다.'},
    {'q': '체이닝 방식에서 적재율 alpha 일 때 탐색의 평균 시간은?',
     'options': ['O(1)', 'O(1 + alpha)', 'O(log N)', 'O(N)'], 'answer': 'B',
     'explain': '해시 계산 O(1)에 평균 체인 길이 alpha 만큼 비교한다.'},
    {'q': '리스트 names 에 이름 10만 개가 있다. 다른 10만 개의 이름 각각이 names 에 있는지 확인하려 한다. 가장 좋은 방법은?',
     'options': ['매번 name in names', 'names 를 set 으로 바꾼 뒤 name in name_set',
                 'names 를 정렬한 뒤 매번 처음부터 비교', 'names.index(name) 사용'], 'answer': 'B',
     'explain': 'set 탐색은 평균 O(1)이라 전체가 약 20만 번 연산이다. list 탐색은 최악의 경우 100억 번이 된다.'},
]


def gen_two_sum(rng):
    tests = []
    for _ in range(12):
        size = rng.randint(2, 15)
        values = rng.sample(range(-50, 50), size)
        first, second = rng.sample(range(size), 2)
        target = values[first] + values[second]
        tests.append((values, target))
    big = rng.sample(range(-10**9, 10**9), 100000)
    tests.append((big, big[12345] + big[99999]))
    return tests


def gen_common(rng):
    pool = ['kim', 'lee', 'park', 'choi', 'jung', 'kang', 'cho', 'yoon', 'jang', 'lim', 'han', 'oh', 'seo', 'shin']
    tests = []
    for _ in range(12):
        tests.append((rng.sample(pool, rng.randint(1, 10)), rng.sample(pool, rng.randint(1, 10))))
    first = ['n%06d' % number for number in rng.sample(range(10**6), 100000)]
    second = ['n%06d' % number for number in rng.sample(range(10**6), 100000)]
    tests.append((first, second))
    return tests


def gen_probe(rng):
    tests = []
    for size in [7, 11, 13, 17, 13, 11, 7, 19, 13, 23]:
        keys = rng.sample(range(0, 200), rng.randint(1, size))
        tests.append((keys, size))
    return tests


def gen_chain(rng):
    tests = []
    for _ in range(10):
        size = rng.choice([5, 7, 11, 13])
        tests.append((rng.sample(range(0, 300), rng.randint(0, 25)), size))
    return tests


def gen_consecutive(rng):
    tests = [([rng.randint(-20, 20) for _ in range(rng.randint(0, 20))],) for _ in range(12)]
    big = list(range(100000))
    rng.shuffle(big)
    tests.append((big,))
    tests.append(([rng.randint(-10**9, 10**9) for _ in range(100000)],))
    return tests


def gen_subarray(rng):
    tests = []
    for _ in range(12):
        values = [rng.randint(-5, 5) for _ in range(rng.randint(1, 20))]
        tests.append((values, rng.randint(-5, 5)))
    tests.append(([rng.randint(-3, 3) for _ in range(100000)], 2))
    return tests


PROBLEMS = [
    {
        'id': 'P6-1', 'level': '하', 'title': '두 수의 합 (Two Sum)', 'func': 'two_sum', 'seed': 601,
        'statement': """
서로 다른 정수 리스트 `numbers`와 정수 `target`이 주어진다. 더해서 `target`이 되는 두 원소의 인덱스 `i < j`를 `(i, j)`로 반환하라.
답은 정확히 하나만 존재한다. (길이 <= 100,000이므로 모든 쌍을 확인하는 O(N^2) 방법으로는 시간이 부족하다)
""",
        'stub': """
def two_sum(numbers, target):
    seen = {}      # 값 -> 인덱스
    # 여기에 코드를 작성하세요
    pass
""",
        'solution': """
def two_sum(numbers, target):
    seen = {}                          # 지금까지 본 값 -> 인덱스
    for index, value in enumerate(numbers):
        need = target - value          # 짝이 되어야 할 값
        if need in seen:               # 평균 O(1) 탐색
            return (seen[need], index)
        seen[value] = index
    return None
""",
        'explanation': """
각 원소에 대해 '짝이 되는 값'이 이미 나왔는지를 딕셔너리로 확인한다. 한 번만 훑으면 되므로 평균 O(N)이다.
정렬 후 두 포인터로도 풀 수 있지만 원래 인덱스를 따로 기억해야 한다. 코딩 테스트 1번 문제로 가장 자주 나오는 유형이다.
""",
        'examples': [(([2, 7, 11, 15], 9), (0, 1)), (([3, 2, 4], 6), (1, 2))],
        'gen': gen_two_sum,
    },
    {
        'id': 'P6-2', 'level': '하', 'title': '듣도 보도 못한 사람', 'func': 'common_names', 'seed': 602,
        'statement': """
듣도 못한 사람의 명단 `heard`와 보도 못한 사람의 명단 `seen`이 주어진다(각 명단 안에는 중복이 없다).
두 명단에 모두 있는 이름을 사전순으로 정렬한 리스트로 반환하라. (각 명단 <= 100,000명)
""",
        'source': '백준 1764 듣보잡',
        'stub': """
def common_names(heard, seen):
    # 여기에 코드를 작성하세요
    pass
""",
        'solution': """
def common_names(heard, seen):
    heard_set = set(heard)
    return sorted(name for name in seen if name in heard_set)
""",
        'explanation': """
한쪽을 집합으로 만들면 다른 쪽의 각 이름을 평균 O(1)에 확인할 수 있다. `sorted(set(heard) & set(seen))`처럼 교집합 연산자를 써도 된다.
`name in heard`처럼 리스트에서 찾으면 최악의 경우 100억 번 비교가 필요하다.
""",
        'examples': [((['ohhenrie', 'charlie', 'baesangwook'], ['obama', 'baesangwook', 'ohhenrie', 'clinton']),
                      ['baesangwook', 'ohhenrie'])],
        'gen': gen_common,
    },
    {
        'id': 'P6-3', 'level': '중', 'title': '선형 조사 해시 테이블 만들기', 'func': 'linear_probe_table', 'seed': 603,
        'statement': """
크기가 `size`인 해시 테이블(처음에는 모든 칸이 `None`)에 서로 다른 정수 `keys`를 차례로 넣는다.
해시 함수는 `key % size`이고 충돌하면 **선형 조사**로 다음 칸(끝 다음은 0번)을 본다.
키의 개수는 `size` 이하이다. 모두 넣은 뒤의 테이블(리스트)을 반환하라.
""",
        'stub': """
def linear_probe_table(keys, size):
    table = [None] * size
    # 여기에 코드를 작성하세요
    return table
""",
        'solution': """
def linear_probe_table(keys, size):
    table = [None] * size
    for key in keys:
        slot = key % size                 # 초기 위치
        while table[slot] is not None:    # 빈칸이 나올 때까지
            slot = (slot + 1) % size      # 다음 칸 (원형으로)
        table[slot] = key
    return table
""",
        'explanation': """
교재 프로그램 6-1의 핵심만 남긴 것이다. 끝에 닿으면 0번으로 돌아가도록 `% size`를 붙이는 것을 잊지 말자.
키 수가 size 이하이므로 빈칸은 반드시 존재하고, 무한 루프는 생기지 않는다.
""",
        'examples': [(([25, 37, 18, 55, 22, 35, 50, 63], 13), [50, 63, None, 55, None, 18, None, None, None, 22, 35, 37, 25])],
        'gen': gen_probe,
    },
    {
        'id': 'P6-4', 'level': '중', 'title': '체이닝 버킷 분석', 'func': 'chain_buckets', 'seed': 604,
        'statement': """
크기 `size`인 체이닝 해시 테이블에 서로 다른 정수 `keys`를 차례로 넣는다(해시 함수 `key % size`, 새 키는 체인의 **맨 앞**에 넣는다).
각 칸에 저장된 키들을 체인의 앞에서부터 나열한 리스트들의 리스트를 반환하라.
""",
        'stub': """
def chain_buckets(keys, size):
    buckets = [[] for _ in range(size)]
    # 여기에 코드를 작성하세요
    return buckets
""",
        'solution': """
def chain_buckets(keys, size):
    buckets = [[] for _ in range(size)]
    for key in keys:
        buckets[key % size].insert(0, key)    # 체인의 맨 앞에 삽입
    return buckets
""",
        'explanation': """
교재 프로그램 6-6처럼 새 노드는 체인의 맨 앞에 붙인다(연결 리스트의 맨 앞 삽입은 O(1)).
파이썬 리스트로 흉내 낼 때 `insert(0, key)`는 O(체인 길이)이지만, 체인이 짧으므로 문제가 없다.
`[[]] * size`로 만들면 모든 칸이 같은 리스트를 가리키는 버그가 생긴다. 리스트 컴프리헨션으로 만들어야 한다.
""",
        'examples': [(([25, 37, 18, 55, 22, 35, 50, 63], 13),
                      [[], [], [], [55], [], [18], [], [], [], [35, 22], [], [63, 50, 37], [25]])],
        'gen': gen_chain,
    },
    {
        'id': 'P6-5', 'level': '상', 'title': '가장 긴 연속된 수', 'func': 'longest_consecutive', 'seed': 605,
        'statement': """
정렬되지 않은 정수 리스트 `values`가 주어진다. 값이 1씩 연속으로 이어지는 수들(예: 4, 5, 6, 7)의 최대 개수를 반환하라.
순서는 상관없고 중복은 하나로 센다. 빈 리스트이면 0이다. **정렬 없이 평균 O(N)**에 해결해 보자.
""",
        'stub': """
def longest_consecutive(values):
    # 힌트: value - 1 이 집합에 없으면 value 는 어떤 연속 구간의 '시작'이다
    pass
""",
        'solution': """
def longest_consecutive(values):
    numbers = set(values)
    best = 0
    for value in numbers:
        if value - 1 not in numbers:          # 구간의 시작인 경우에만 센다
            length = 1
            while value + length in numbers:
                length += 1
            best = max(best, length)
    return best
""",
        'explanation': """
모든 수에서 위로 세어 올라가면 O(N^2)가 될 수 있다. '구간의 시작'(value-1이 없는 수)에서만 세면 각 수는 많아야 두 번 확인되므로 평균 O(N)이다.
집합의 평균 O(1) 탐색을 이용하는 대표적인 문제이다. 정렬로 풀면 O(N log N)이다.
""",
        'examples': [(([100, 4, 200, 1, 3, 2],), 4), (([0, 3, 7, 2, 5, 8, 4, 6, 0, 1],), 9), (([],), 0)],
        'gen': gen_consecutive,
    },
    {
        'id': 'P6-6', 'level': '상', 'title': '합이 K인 구간의 수', 'func': 'count_subarrays', 'seed': 606,
        'statement': """
정수 리스트 `values`(음수 포함)와 정수 `target`이 주어진다. 연속된 구간(길이 1 이상) 중 원소의 합이 `target`인 구간의 개수를 반환하라.
(길이 <= 100,000)
""",
        'stub': """
def count_subarrays(values, target):
    # 누적 합(prefix sum)과 딕셔너리를 함께 써 보세요
    pass
""",
        'solution': """
from collections import defaultdict

def count_subarrays(values, target):
    prefix_count = defaultdict(int)     # 누적 합 -> 지금까지 나온 횟수
    prefix_count[0] = 1                 # 아무것도 더하지 않은 상태
    running, answer = 0, 0
    for value in values:
        running += value
        answer += prefix_count[running - target]   # 앞쪽 누적 합 중 running - target 인 것의 수
        prefix_count[running] += 1
    return answer
""",
        'explanation': """
구간 (i, j]의 합은 prefix[j] - prefix[i]이다. 이 값이 target이려면 prefix[i] = prefix[j] - target이어야 한다.
지금까지 나온 누적 합의 개수를 딕셔너리에 저장해 두면, 구간의 끝마다 O(1)로 답을 더할 수 있다. 전체 O(N)이다.
음수가 있으므로 두 포인터 기법은 쓸 수 없다. `prefix_count[0] = 1` 초기화를 빠뜨리는 실수가 가장 흔하다.
""",
        'examples': [(([1, 1, 1], 2), 2), (([1, 2, 3], 3), 2), (([1, -1, 0], 0), 3)],
        'gen': gen_subarray,
    },
]
