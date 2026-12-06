PART = {'no': 7, 'title': '정렬', 'slug': 'part07_sort',
        'page': 'pages/08-part07-sort.md'}

RECAP = """
| 정렬 | 최선 | 평균 | 최악 | 추가 메모리 | 안정성 |
|---|---|---|---|---|---|
| 선택 | N^2 | N^2 | N^2 | 1 | 불안정 |
| 삽입 | N | N^2 | N^2 | 1 | 안정 |
| 쉘 | N log N | 간격 수열에 따라 다름 | N^1.5 (3h+1) | 1 | 불안정 |
| 힙 | N log N | N log N | N log N | 1 | 불안정 |
| 합병 | N log N | N log N | N log N | N | 안정 |
| 퀵 | N log N | N log N | N^2 | log N (재귀) | 불안정 |
| 기수(LSD) | WN | WN | WN | N + R | 안정 |

- 비교 기반 정렬의 하한은 Omega(N log N)이다. 기수 정렬은 비교를 하지 않으므로 이 하한의 적용을 받지 않는다.
- **안정 정렬**: 값이 같은 원소의 원래 순서가 유지된다. 여러 기준으로 차례대로 정렬할 때 중요하다.
- 파이썬 `sorted`, `list.sort`는 안정 정렬이다(Timsort, 3.11부터 Powersort 합병 정책). `key=`로 기준을 정한다.
"""

QUIZ = [
    {'q': '이미 오름차순으로 정렬된 N개의 원소를 정렬할 때 가장 빠른 것은? (교재 방식 구현 기준)',
     'options': ['선택 정렬', '삽입 정렬', '맨 앞 원소를 피벗으로 쓰는 퀵 정렬', '힙 정렬'], 'answer': 'B',
     'explain': '삽입 정렬은 각 원소가 한 번 비교하고 멈추므로 O(N). 퀵 정렬은 이 경우 최악인 O(N^2)이 된다.'},
    {'q': '다음 중 안정 정렬이 아닌 것은?',
     'options': ['삽입 정렬', '합병 정렬', 'LSD 기수 정렬', '힙 정렬'], 'answer': 'D',
     'explain': '힙 정렬은 루트와 마지막 원소를 교환하는 과정에서 같은 값의 순서가 바뀔 수 있다.'},
    {'q': '합병 정렬의 시간 복잡도가 입력과 상관없이 O(N log N)인 이유로 가장 알맞은 것은?',
     'options': ['피벗을 잘 고르기 때문', '항상 절반으로 나누어 높이가 log N이고, 각 층의 합병이 O(N)이기 때문',
                 '추가 메모리를 쓰지 않기 때문', '비교를 하지 않기 때문'], 'answer': 'B',
     'explain': '분할이 입력 값과 상관없이 항상 반반이므로 최악의 경우가 따로 없다.'},
    {'q': '[(2, "b"), (1, "a"), (2, "a")] 를 sorted(data, key=lambda item: item[0]) 로 정렬한 결과는?',
     'options': ['[(1,"a"), (2,"a"), (2,"b")]', '[(1,"a"), (2,"b"), (2,"a")]',
                 '[(2,"b"), (2,"a"), (1,"a")]', '결과를 예측할 수 없다'], 'answer': 'B',
     'explain': 'sorted 는 안정 정렬이므로 key 가 같은 (2,"b")와 (2,"a")는 원래 순서를 유지한다.'},
    {'q': '비교 기반 정렬 알고리즘의 최악 시간 복잡도에 대한 하한은?',
     'options': ['Omega(N)', 'Omega(N log N)', 'Omega(N^2)', 'Omega(log N)'], 'answer': 'B',
     'explain': 'N!가지 순서를 구별하려면 결정 트리의 높이가 log2(N!), 즉 Omega(N log N) 이상이어야 한다.'},
]


def gen_sort(rng):
    tests = [([rng.randint(-50, 50) for _ in range(rng.randint(0, 25))],) for _ in range(12)]
    tests.append((list(range(6000)),))
    return tests


def gen_members(rng):
    names = ['Junkyu', 'Dohyun', 'Sunyoung', 'Minji', 'Hana', 'Seojun', 'Yuna', 'Jiho', 'Eunwoo', 'Ara']
    tests = []
    for _ in range(12):
        tests.append(([[rng.randint(15, 25), rng.choice(names)] for _ in range(rng.randint(1, 12))],))
    tests.append(([[rng.randint(1, 200), rng.choice(names)] for _ in range(100000)],))
    return tests


def gen_merge_sort(rng):
    tests = [([rng.randint(-100, 100) for _ in range(rng.randint(0, 30))],) for _ in range(12)]
    tests.append(([rng.randint(-10**9, 10**9) for _ in range(100000)],))
    return tests


def gen_kth(rng):
    tests = []
    for _ in range(12):
        values = [rng.randint(-30, 30) for _ in range(rng.randint(1, 25))]
        tests.append((values, rng.randint(1, len(values))))
    big = [rng.randint(-10**9, 10**9) for _ in range(200000)]
    tests.append((big, 100000))
    tests.append((list(range(200000)), 1))
    return tests


def gen_inversions(rng):
    tests = [([rng.randint(1, 10) for _ in range(rng.randint(1, 20))],) for _ in range(12)]
    tests.append(([rng.randint(-10**9, 10**9) for _ in range(100000)],))
    tests.append((list(range(100000, 0, -1)),))
    return tests


def gen_largest(rng):
    tests = [([rng.randint(0, 120) for _ in range(rng.randint(1, 10))],) for _ in range(12)]
    tests.append(([0, 0, 0],))
    tests.append(([rng.randint(0, 1000) for _ in range(50000)],))
    return tests


PROBLEMS = [
    {
        'id': 'P7-1', 'level': '하', 'title': '삽입 정렬 직접 구현', 'func': 'insertion_sort', 'seed': 701,
        'statement': """
정수 리스트 `values`를 **삽입 정렬**로 오름차순 정렬하여 반환하라. `sorted()`, `sort()`는 쓰지 않는다.
채점 테스트에는 이미 정렬된 원소 6,000개가 들어 있다. 삽입 정렬의 최선 경우가 O(N)이 되도록 구현했는지 확인해 보자.
""",
        'stub': """
def insertion_sort(values):
    # 여기에 코드를 작성하세요
    return values
""",
        'solution': """
def insertion_sort(values):
    for current in range(1, len(values)):
        item = values[current]
        position = current
        while position > 0 and values[position - 1] > item:   # 더 큰 값을 오른쪽으로 민다
            values[position] = values[position - 1]
            position -= 1
        values[position] = item                               # 빈자리에 삽입
    return values
""",
        'explanation': """
`while` 조건에 `values[position - 1] > item`을 함께 두었기 때문에 이미 정렬된 입력에서는 비교 한 번 만에 멈춘다.
그래서 최선의 경우가 O(N)이 된다. 원본 프로그램 7-2처럼 `for`로 끝까지 비교하면 결과는 같아도 항상 O(N^2)이다.
`>`를 `>=`로 바꾸면 같은 값의 순서가 바뀌어 안정성을 잃는다.
""",
        'examples': [(([5, 2, 4, 6, 1, 3],), [1, 2, 3, 4, 5, 6]), (([],), [])],
        'gen': gen_sort,
        'time_limit': 1,
    },
    {
        'id': 'P7-2', 'level': '하', 'title': '나이순 정렬 (안정 정렬)', 'func': 'sort_members', 'seed': 702,
        'statement': """
회원 정보가 `[나이, 이름]` 리스트로 가입한 순서대로 주어진다. 나이가 적은 순으로 정렬하고,
나이가 같으면 **먼저 가입한 사람이 앞에** 오도록 정렬한 리스트를 반환하라.
""",
        'source': '백준 10814 나이순 정렬',
        'stub': """
def sort_members(members):
    # 여기에 코드를 작성하세요
    pass
""",
        'solution': """
def sort_members(members):
    return sorted(members, key=lambda member: member[0])   # 파이썬 sorted 는 안정 정렬
""",
        'explanation': """
`sorted`는 안정 정렬이므로 나이(key)가 같으면 원래 순서, 즉 가입 순서가 그대로 유지된다.
`sorted(members)`처럼 key 없이 정렬하면 나이가 같을 때 이름순으로 정렬되어 틀린다.
안정성이 '여러 기준 정렬'에서 왜 중요한지 보여 주는 문제이다.
""",
        'examples': [(([[21, 'Junkyu'], [21, 'Dohyun'], [20, 'Sunyoung']],), [[20, 'Sunyoung'], [21, 'Junkyu'], [21, 'Dohyun']])],
        'gen': gen_members,
    },
    {
        'id': 'P7-3', 'level': '중', 'title': '합병 정렬 직접 구현', 'func': 'merge_sort', 'seed': 703,
        'statement': """
정수 리스트 `values`를 **합병 정렬**로 오름차순 정렬한 새 리스트를 반환하라. (`sorted()`, `sort()` 사용 금지, 길이 <= 100,000)
""",
        'stub': """
def merge_sort(values):
    if len(values) <= 1:
        return values
    # 반으로 나누어 각각 정렬한 뒤 합병하세요
    pass
""",
        'solution': """
def merge_sort(values):
    if len(values) <= 1:
        return values
    mid = len(values) // 2
    left = merge_sort(values[:mid])
    right = merge_sort(values[mid:])
    merged, left_pos, right_pos = [], 0, 0
    while left_pos < len(left) and right_pos < len(right):
        if left[left_pos] <= right[right_pos]:      # 같으면 왼쪽 먼저 (안정 정렬)
            merged.append(left[left_pos])
            left_pos += 1
        else:
            merged.append(right[right_pos])
            right_pos += 1
    merged.extend(left[left_pos:])                  # 남은 부분 붙이기
    merged.extend(right[right_pos:])
    return merged
""",
        'explanation': """
순환 깊이는 log2(100,000), 약 17이므로 재귀 한도 걱정이 없다. 슬라이싱 때문에 추가 메모리가 들지만 시간은 O(N log N)이다.
교재 프로그램 7-6처럼 보조 리스트 하나를 재사용하면 메모리 할당을 줄일 수 있다.
""",
        'examples': [(([38, 27, 43, 3, 9, 82, 10],), [3, 9, 10, 27, 38, 43, 82]), (([1],), [1])],
        'gen': gen_merge_sort,
        'time_limit': 5,
    },
    {
        'id': 'P7-4', 'level': '중', 'title': 'K번째로 작은 수 (퀵 선택)', 'func': 'kth_smallest', 'seed': 704,
        'statement': """
정수 리스트 `values`에서 `k`번째로 작은 수(1번째가 최솟값)를 반환하라. 정렬하지 않고
**퀵 정렬의 분할(partition)**을 이용해 평균 O(N)에 구해 보자. (길이 <= 200,000, 이미 정렬된 입력도 있다)
""",
        'source': '백준 11004 K번째 수',
        'stub': """
import random

def kth_smallest(values, k):
    # 피벗을 무작위로 고르고, 피벗보다 작은/같은/큰 그룹으로 나눠 k 가 속한 쪽만 계속 보세요
    pass
""",
        'solution': """
import random

def kth_smallest(values, k):
    candidates = values
    while True:
        pivot = random.choice(candidates)                    # 무작위 피벗: 정렬된 입력에서도 안전
        smaller = [value for value in candidates if value < pivot]
        equal_count = sum(1 for value in candidates if value == pivot)
        if k <= len(smaller):
            candidates = smaller                             # 답은 작은 쪽에
        elif k <= len(smaller) + equal_count:
            return pivot                                     # 답이 피벗
        else:
            k -= len(smaller) + equal_count
            candidates = [value for value in candidates if value > pivot]
""",
        'explanation': """
분할한 뒤 k가 속한 쪽만 계속 보므로 평균 비교 횟수는 N + N/2 + N/4 + ... = 2N, 즉 O(N)이다(퀵 선택, Hoare 1961).
맨 앞 원소를 피벗으로 쓰면 정렬된 입력에서 O(N^2)이 된다. 무작위 피벗을 쓰거나 '같은 값' 그룹을 따로 세는 것이 중요하다.
실전에서는 `sorted(values)[k-1]`(O(N log N))도 충분히 빠르다. 두 방법의 시간을 직접 비교해 보자.
""",
        'examples': [(([4, 1, 2, 3, 5], 2), 2), (([7, 7, 7], 3), 7), (([-1], 1), -1)],
        'gen': gen_kth,
        'time_limit': 5,
    },
    {
        'id': 'P7-5', 'level': '상', 'title': '역순쌍의 개수', 'func': 'count_inversions', 'seed': 705,
        'statement': """
리스트 `values`에서 `i < j`이면서 `values[i] > values[j]`인 쌍 (i, j)의 개수를 반환하라.
이 값은 버블 정렬을 할 때 일어나는 교환 횟수와 같다. (길이 <= 100,000이므로 모든 쌍을 세는 방법으로는 시간이 부족하다)
""",
        'source': '백준 1517 버블 소트',
        'stub': """
def count_inversions(values):
    # 합병 정렬의 합병 단계에서 '오른쪽 원소가 먼저 나갈 때' 무엇을 세면 될까?
    pass
""",
        'solution': """
def count_inversions(values):
    def sort_count(items):
        if len(items) <= 1:
            return items, 0
        mid = len(items) // 2
        left, left_count = sort_count(items[:mid])
        right, right_count = sort_count(items[mid:])
        merged, total = [], left_count + right_count
        left_pos = right_pos = 0
        while left_pos < len(left) and right_pos < len(right):
            if left[left_pos] <= right[right_pos]:
                merged.append(left[left_pos])
                left_pos += 1
            else:
                merged.append(right[right_pos])
                right_pos += 1
                total += len(left) - left_pos       # 왼쪽에 남은 원소는 모두 이 원소보다 크다
        merged.extend(left[left_pos:])
        merged.extend(right[right_pos:])
        return merged, total

    return sort_count(values)[1]
""",
        'explanation': """
합병할 때 오른쪽 원소가 먼저 나가면, 아직 남아 있는 왼쪽 원소들은 모두 그 원소보다 크고 위치는 앞에 있다.
즉 그만큼의 역순쌍이 생긴다. 합병 정렬과 같은 O(N log N)이다. 같은 값은 역순쌍이 아니므로 `<=`를 써야 한다.
답은 최대 약 50억이지만 파이썬 정수는 넘치지 않는다. C++/Java에서는 64비트 정수를 써야 한다.
""",
        'examples': [(([3, 2, 1],), 3), (([1, 2, 3],), 0), (([2, 4, 1, 3, 5],), 3)],
        'gen': gen_inversions,
        'time_limit': 5,
    },
    {
        'id': 'P7-6', 'level': '상', 'title': '가장 큰 수 만들기', 'func': 'largest_number', 'seed': 706,
        'statement': """
0 이상의 정수 리스트 `numbers`의 수들을 모두 이어 붙여 만들 수 있는 가장 큰 수를 **문자열**로 반환하라.
예를 들어 [3, 30, 34, 5, 9]이면 "9534330"이다. 모든 수가 0이면 "0"을 반환한다.
""",
        'stub': """
from functools import cmp_to_key

def largest_number(numbers):
    # 두 수 a, b 중 무엇을 앞에 둘지 어떻게 정할까?
    pass
""",
        'solution': """
from functools import cmp_to_key

def largest_number(numbers):
    texts = [str(number) for number in numbers]

    def compare(first, second):
        if first + second > second + first:     # first 를 앞에 두는 것이 더 크면
            return -1                           # first 가 먼저
        if first + second < second + first:
            return 1
        return 0

    texts.sort(key=cmp_to_key(compare))
    answer = ''.join(texts)
    return '0' if answer[0] == '0' else answer
""",
        'explanation': """
'3'과 '30'은 사전순으로는 '30'이 크지만 이어 붙이면 '330' > '303'이므로 '3'이 앞에 와야 한다.
두 문자열 a, b를 a+b와 b+a로 비교하는 기준은 추이성이 성립하므로 정렬 기준으로 쓸 수 있다.
`cmp_to_key`로 비교 함수를 key로 바꾼다. 모든 수가 0일 때 "000"이 아니라 "0"을 반환해야 한다.
""",
        'examples': [(([6, 10, 2],), '6210'), (([3, 30, 34, 5, 9],), '9534330'), (([0, 0],), '0')],
        'gen': gen_largest,
    },
]
