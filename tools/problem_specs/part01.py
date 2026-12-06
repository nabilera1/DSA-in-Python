PART = {'no': 1, 'title': '자료구조를 배우기 위한 준비', 'slug': 'part01_basics',
        'page': 'pages/02-part01-basics.md'}

RECAP = """
- **자료구조** = 데이터 + 그 데이터에 대한 연산. **ADT**는 '무엇을 하는가'만 정하고, 자료구조는 '어떻게 하는가'까지 정한다.
- **시간 복잡도**: 입력 크기 N에 대해 기본 연산이 몇 번 실행되는지를 N의 함수로 나타낸 것. 보통 **최악의 경우**로 표현한다.
- 빠른 순서: O(1) < O(log N) < O(N) < O(N log N) < O(N^2) < O(2^N)
- **순환(재귀)**: 함수가 자기 자신을 호출. 반드시 **기저 사례(멈추는 조건)**가 있어야 하고, 호출할 때마다 문제가 작아져야 한다.
- 파이썬 기본 재귀 한도는 약 1000. 대회에서는 `sys.setrecursionlimit()`을 늘리거나 반복문으로 바꾼다.
"""

QUIZ = [
    {'q': '다음 중 입력 크기 N이 매우 클 때 가장 빠르게 증가하는 함수는?',
     'options': ['N log N', 'N^2', '2^N', 'N^3'], 'answer': 'C',
     'explain': '지수 함수 2^N은 어떤 다항 함수보다도 빠르게 증가한다.'},
    {'q': '파이썬 리스트 numbers 에 대해 시간 복잡도가 O(N)인 연산은?',
     'options': ['numbers[5]', 'numbers.append(7)', 'numbers.pop()', 'numbers.pop(0)'], 'answer': 'D',
     'explain': 'pop(0)은 맨 앞을 지운 뒤 나머지 원소를 모두 한 칸씩 당겨야 하므로 O(N)이다.'},
    {'q': '최악 경우 분석(worst-case analysis)의 의미로 가장 알맞은 것은?',
     'options': ['가장 자주 나오는 입력에서의 시간', '어떤 입력이 와도 이 시간을 넘지 않는다는 상한',
                 '가장 빠른 입력에서의 시간', '평균적인 입력에서의 시간'], 'answer': 'B',
     'explain': '최악 경우는 수행 시간의 상한(upper bound)을 보장한다.'},
    {'q': '원판 10개짜리 하노이 탑을 옮기는 최소 이동 횟수는?',
     'options': ['100', '512', '1023', '1024'], 'answer': 'C',
     'explain': '최소 이동 횟수는 2^n - 1 이므로 2^10 - 1 = 1023.'},
    {'q': '순환 함수에 기저 사례(base case)가 없으면 파이썬에서 보통 어떤 일이 생기는가?',
     'options': ['결과가 0이 된다', 'RecursionError가 발생한다', '자동으로 반복문으로 바뀐다', '컴파일 오류가 난다'],
     'answer': 'B', 'explain': '호출이 끝없이 쌓여 재귀 한도를 넘으면 RecursionError가 발생한다.'},
]


def gen_find_max(rng):
    tests = [([rng.randint(-100, 100) for _ in range(rng.randint(1, 30))],) for _ in range(10)]
    tests.append(([7] * 50,))
    tests.append(([rng.randint(-10**9, 10**9) for _ in range(100000)],))
    return tests


def gen_palindrome(rng):
    tests = []
    for _ in range(12):
        half = ''.join(rng.choice('ab') for _ in range(rng.randint(0, 8)))
        middle = rng.choice(['', 'c'])
        word = half + middle + half[::-1]
        if rng.random() < 0.4 and word:
            word = word + rng.choice('xy')
        tests.append((word,))
    return tests


def gen_power(rng):
    tests = [(rng.randint(0, 50), rng.randint(0, 30), rng.randint(2, 1000)) for _ in range(10)]
    tests.append((2, 10**18, 1_000_000_007))
    tests.append((123456789, 987654321987654321, 998244353))
    return tests


def gen_hanoi(rng):
    return [(disks,) for disks in range(1, 13)]


def gen_subset(rng):
    tests = []
    for _ in range(12):
        size = rng.randint(1, 16)
        values = [rng.randint(-10, 10) for _ in range(size)]
        tests.append((values, rng.randint(-15, 15)))
    tests.append(([0] * 18, 0))
    return tests


PROBLEMS = [
    {
        'id': 'P1-1', 'level': '하', 'title': '최댓값과 그 위치', 'func': 'find_max', 'seed': 101,
        'statement': """
정수 리스트 `values`가 주어진다. 최댓값과, 최댓값이 **처음** 나오는 인덱스를 `(최댓값, 인덱스)` 튜플로 반환하라.
내장 함수 `max()`, `index()`를 쓰지 말고 반복문으로 직접 구현해 보자. (1 <= 길이 <= 100,000)
""",
        'stub': """
def find_max(values):
    # 여기에 코드를 작성하세요
    pass
""",
        'solution': """
def find_max(values):
    best_value = values[0]          # 첫 원소를 임시 최댓값으로
    best_index = 0
    for index in range(1, len(values)):
        if values[index] > best_value:   # '>' 이므로 같은 값이면 처음 위치가 유지됨
            best_value = values[index]
            best_index = index
    return (best_value, best_index)
""",
        'explanation': """
첫 원소를 임시 최댓값으로 두고 나머지를 한 번씩 비교한다. 비교 횟수는 N-1번이므로 O(N)이다.
`>=`로 쓰면 같은 값이 나올 때마다 위치가 바뀌어 '마지막' 위치가 답이 되므로 주의한다.
""",
        'examples': [(([3, 9, 2, 9, 1],), (9, 1)), (([-5],), (-5, 0)), (([-3, -1, -2],), (-1, 1))],
        'gen': gen_find_max,
    },
    {
        'id': 'P1-2', 'level': '하', 'title': '순환으로 회문 판정', 'func': 'is_palindrome', 'seed': 102,
        'statement': """
문자열 `text`가 앞에서 읽으나 뒤에서 읽으나 같으면 `True`, 아니면 `False`를 반환하라.
**반복문 없이 순환(재귀)으로** 구현해 보자. 빈 문자열과 한 글자 문자열은 회문이다.
힌트: 첫 글자와 마지막 글자가 같고, 가운데 부분 `text[1:-1]`도 회문이면 회문이다.
""",
        'stub': """
def is_palindrome(text):
    # 기저 사례를 먼저 쓰세요
    pass
""",
        'solution': """
def is_palindrome(text):
    if len(text) <= 1:                 # 기저 사례
        return True
    if text[0] != text[-1]:
        return False
    return is_palindrome(text[1:-1])   # 양 끝을 떼어낸 더 작은 문제
""",
        'explanation': """
매번 양 끝 두 글자를 비교하고 문제 크기를 2씩 줄인다. 호출 횟수는 약 N/2번이다.
슬라이싱 `text[1:-1]`이 새 문자열을 만들기 때문에 전체 시간은 O(N^2)가 된다.
인덱스 두 개(left, right)를 매개변수로 넘기면 O(N)으로 줄일 수 있다.
""",
        'examples': [(('level',), True), (('abca',), False), (('',), True)],
        'gen': gen_palindrome,
    },
    {
        'id': 'P1-3', 'level': '중', 'title': '빠른 거듭제곱 (분할 정복)', 'func': 'fast_power', 'seed': 103,
        'statement': """
`base`의 `exponent`제곱을 `mod`로 나눈 나머지를 반환하라. `exponent`는 최대 10^18이므로
`exponent`번 곱하면 끝나지 않는다. 내장 함수 `pow(base, exponent, mod)`를 쓰지 말고 순환으로 구현하라.
힌트: a^(2k) = (a^k)^2,  a^(2k+1) = (a^k)^2 * a
""",
        'source': '백준 1629 곱셈',
        'stub': """
def fast_power(base, exponent, mod):
    # 여기에 코드를 작성하세요
    pass
""",
        'solution': """
def fast_power(base, exponent, mod):
    if exponent == 0:
        return 1 % mod                    # mod 가 1 이면 답은 0
    half = fast_power(base, exponent // 2, mod)
    result = half * half % mod
    if exponent % 2 == 1:                 # 홀수이면 base 를 한 번 더 곱한다
        result = result * base % mod
    return result
""",
        'explanation': """
지수를 절반으로 줄이며 순환하므로 호출 깊이는 log2(10^18), 약 60이다. 시간 복잡도는 O(log N)이다.
`half`를 한 번만 계산해 재사용하는 것이 핵심이다. `fast_power(...) * fast_power(...)`처럼 두 번 호출하면 다시 O(N)이 된다.
""",
        'examples': [((10, 11, 12), 4), ((2, 10, 1000), 24), ((5, 0, 7), 1)],
        'gen': gen_power,
    },
    {
        'id': 'P1-4', 'level': '중', 'title': '하노이 탑 이동 순서', 'func': 'hanoi_moves', 'seed': 104,
        'statement': """
원판 `disks`개가 1번 기둥에 쌓여 있다. 모두 3번 기둥으로 옮기는 **최소 이동 순서**를
`(출발 기둥, 도착 기둥)` 튜플의 리스트로 반환하라. 작은 원판 위에 큰 원판을 놓을 수 없다.
""",
        'source': '백준 11729 하노이 탑 이동 순서',
        'stub': """
def hanoi_moves(disks):
    moves = []
    # 도움 함수를 만들어 순환으로 구현해 보세요
    return moves
""",
        'solution': """
def hanoi_moves(disks):
    moves = []

    def move(count, source, via, target):
        if count == 0:
            return
        move(count - 1, source, target, via)   # 위의 count-1 개를 보조 기둥으로
        moves.append((source, target))         # 가장 큰 원판을 목표 기둥으로
        move(count - 1, via, source, target)   # 보조 기둥의 count-1 개를 목표 기둥으로

    move(disks, 1, 2, 3)
    return moves
""",
        'explanation': """
이동 횟수를 T(n)이라 하면 T(n) = 2T(n-1) + 1, T(0) = 0이므로 T(n) = 2^n - 1이다.
작은 문제 두 개와 한 번의 이동으로 큰 문제를 푸는 순환 구조가 가장 잘 드러나는 예이다.
""",
        'examples': [((1,), [(1, 3)]), ((2,), [(1, 2), (1, 3), (2, 3)])],
        'gen': gen_hanoi,
    },
    {
        'id': 'P1-5', 'level': '상', 'title': '부분수열의 합', 'func': 'count_subsets', 'seed': 105,
        'statement': """
정수 리스트 `values`(길이 1 이상 20 이하)에서 원소를 하나 이상 골라 만든 부분수열 중
합이 `target`인 것의 개수를 반환하라. 같은 값이라도 위치가 다르면 다른 원소로 센다.
""",
        'source': '백준 1182 부분수열의 합',
        'stub': """
def count_subsets(values, target):
    # 각 원소를 '고른다/안 고른다' 두 갈래로 나누는 순환을 생각해 보세요
    pass
""",
        'solution': """
def count_subsets(values, target):
    size = len(values)

    def explore(index, total):
        if index == size:                       # 모든 원소에 대해 결정을 마쳤으면
            return 1 if total == target else 0
        return (explore(index + 1, total + values[index])    # 고른다
                + explore(index + 1, total))                 # 안 고른다

    count = explore(0, 0)
    return count - 1 if target == 0 else count  # 아무것도 고르지 않은 경우(합 0)는 제외
""",
        'explanation': """
각 원소마다 '고른다/안 고른다' 두 갈래로 나뉘므로 전체 경우의 수는 2^N이고 시간 복잡도는 O(2^N)이다.
N이 20이면 약 100만 가지라 충분히 빠르다. 공집합의 합은 0이므로 target이 0일 때는 1을 빼야 한다.
대회에서 흔히 틀리는 부분이다.
""",
        'examples': [(([-7, -3, -2, 5, 8], 0), 1), (([1, 1, 1], 2), 3), (([0, 0], 0), 3)],
        'gen': gen_subset,
    },
]
