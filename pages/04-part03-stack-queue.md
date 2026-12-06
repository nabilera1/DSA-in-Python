# 04. Part 3 스택과 큐

**학습 목표**

- 스택(LIFO)과 큐(FIFO)의 연산과 시간 복잡도를 설명하고, 리스트와 연결 리스트로 구현할 수 있다.
- 스택을 이용해 괄호 검사, 중위-후위 표기 변환, 후위 표기식 계산을 할 수 있다.
- 파이썬에서 큐를 `collections.deque`로 구현해야 하는 이유를 설명할 수 있다.
- 단조 스택으로 '다음 큰 수' 유형의 문제를 O(N)에 풀 수 있다.

## 이 단원의 자료

<!-- AUTO:LINKS part03 -->
| 학습 자료 | 바로 가기 |
|---|---|
| 실습 노트북 (자동 채점) | [Colab 에서 열기](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part03_stack_queue_practice.ipynb) / [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/notebooks/part03_stack_queue_practice.ipynb) |
| 단계별 시각화 | [stack-queue.html](https://nabilera1.github.io/DSA-in-Python/visualizer/stack-queue.html) |
| 학생 활동지 | [활동지](04-1-part03-worksheet.md) |
| 예상 시험 문제 | [난이도별 문제](04-2-part03-exam.md) |
| 이 단원 소스코드 전체 (zip) | [part03_stack_queue_code.zip](https://github.com/nabilera1/DSA-in-Python/blob/main/downloads/part03_stack_queue_code.zip) |

**이 단원의 소스코드**

| 파일 | 내용 | 보기 | 내려받기 |
|---|---|---|---|
| `deque_demo.py` | [프로그램 3-5] 데크(Deque, Double-Ended Queue) - collections.deque | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part03_stack_queue/deque_demo.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part03_stack_queue/deque_demo.py) |
| `linked_queue.py` | [프로그램 3-4] 단순 연결 리스트로 구현한 큐 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part03_stack_queue/linked_queue.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part03_stack_queue/linked_queue.py) |
| `linked_stack.py` | [프로그램 3-2] 단순 연결 리스트로 구현한 스택 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part03_stack_queue/linked_stack.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part03_stack_queue/linked_stack.py) |
| `list_queue.py` | [프로그램 3-3] 파이썬 리스트로 구현한 큐 (Queue) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part03_stack_queue/list_queue.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part03_stack_queue/list_queue.py) |
| `list_stack.py` | [프로그램 3-1] 파이썬 리스트로 구현한 스택 (Stack) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part03_stack_queue/list_stack.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part03_stack_queue/list_stack.py) |
| `stack_applications.py` | [보충 학습] 스택의 응용 - 강의 PPT 3.2절 보충, 연습문제 3-45, 3-47, 3-50 관련 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part03_stack_queue/stack_applications.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part03_stack_queue/stack_applications.py) |

> 내려받기: "원본 파일"을 연 뒤 다른 이름으로 저장하거나, zip 파일을 받는다. 모든 코드는 `python 파일명.py`로 바로 실행된다.
<!-- /AUTO -->

---

## 6차시. 스택과 스택의 응용

### 스택(Stack): 마지막에 넣은 것을 먼저

접시를 쌓았다가 위에서부터 꺼내는 모습을 떠올리면 된다. 넣고 빼는 곳이 **한쪽 끝(top)** 뿐이다.

| 연산 | 파이썬 리스트 구현 | 시간 |
|---|---|---|
| push(x) | `stack.append(x)` | O(1) |
| pop() | `stack.pop()` | O(1) |
| peek() | `stack[-1]` | O(1) |
| is_empty() | `not stack` | O(1) |

리스트의 **끝**을 top으로 쓰는 것이 핵심이다. 앞(0번)을 top으로 쓰면 `insert(0, x)`와 `pop(0)` 때문에 O(N)이 된다. 연결 리스트로 만들 때는 반대로 head를 top으로 쓴다(맨 앞 삽입/삭제가 O(1)이므로).

> **원본 코드 수정 사항.** 원본 프로그램 3-1의 `pop()`은 빈 스택에서 조용히 `None`을 반환한다. 이 책에서는 `IndexError`를 발생시켜 실수를 바로 알 수 있게 했다. 프로그램 3-2는 `global top`, `global size`를 사용했는데, 스택을 여러 개 쓸 수 있도록 클래스로 묶었다.

### 응용 1: 괄호 검사

여는 괄호는 push한다. 닫는 괄호가 오면 pop해서 짝이 맞는지 확인한다. 끝났을 때 스택이 비어 있어야 올바른 괄호이다.

```python
PAIRS = {')': '(', ']': '[', '}': '{'}

def is_balanced(expression):
    stack = []
    for char in expression:
        if char in '([{':
            stack.append(char)
        elif char in PAIRS:
            if not stack or stack.pop() != PAIRS[char]:
                return False
    return not stack
```

### 응용 2: 후위 표기식

사람은 `(3 + 4) * 2`처럼 연산자를 가운데에 쓰는 **중위 표기**를 쓴다. 컴퓨터는 괄호가 필요 없는 **후위 표기** `3 4 + 2 *`를 더 쉽게 계산한다.

- **후위 표기식 계산**: 피연산자는 push한다. 연산자가 오면 두 개를 pop해서 계산하고 결과를 push한다. 먼저 꺼낸 것이 **오른쪽** 피연산자이다.
- **중위 -> 후위 변환**: 연산자를 스택에 쌓되, 스택 위의 연산자가 우선순위가 같거나 높으면 먼저 내보낸다. 다익스트라가 1961년에 제안한 **shunting-yard(조차장) 알고리즘**이다.

[스택과 큐 시각화](https://nabilera1.github.io/DSA-in-Python/visualizer/stack-queue.html)의 "중위 -> 후위 변환"과 "후위 표기식 계산" 탭에서 같은 식을 이어서 실행해 보자.

### 6차시 확인 퀴즈

1. 빈 스택에 A, B, C를 차례로 push하고 pop, push(D), pop, pop을 하면 남는 것은?
2. 중위 표기식 `A + B * C`를 후위 표기식으로 바꾸면?

<details>
<summary>정답과 해설</summary>

1. A. 과정: [A, B, C] -> pop(C) -> [A, B] -> push D -> [A, B, D] -> pop(D) -> pop(B) -> [A]
2. `A B C * +`. `*`가 `+`보다 우선순위가 높아 먼저 계산된다.

</details>

---

## 7차시. 큐와 데크, 단조 스택

### 큐(Queue): 먼저 넣은 것을 먼저

줄을 서는 모습과 같다. 뒤(rear)로 들어가서 앞(front)으로 나온다.

```python
from collections import deque

queue = deque()
queue.append('apple')      # add (enqueue)
queue.popleft()            # remove (dequeue)
```

**`list.pop(0)`을 쓰면 안 되는 이유.** 맨 앞을 꺼낼 때마다 나머지 원소를 모두 당겨야 하므로 O(N)이다. 원소 10만 개를 큐에 넣었다 빼면 약 50억 번의 이동이 일어난다. 백준 2164 '카드2'는 바로 이 차이를 시험하는 문제이다. `deque`의 `popleft()`는 O(1)이다.

연결 리스트로 큐를 만들 때는 front(꺼내는 쪽)와 rear(넣는 쪽) 두 참조를 둔다. 마지막 원소를 꺼내 큐가 비면 **rear도 None으로** 만들어야 한다. 자주 하는 실수이다.

### 데크(Deque)

양쪽 끝에서 모두 넣고 뺄 수 있다(Double-Ended Queue). `append`, `appendleft`, `pop`, `popleft`가 모두 O(1)이고, `rotate(k)`로 원을 돌릴 수 있다. 단, `dq[i]`처럼 가운데에 접근하는 것은 O(N)이다.

### 단조 스택(Monotonic Stack)

"각 원소의 오른쪽에서 처음 만나는 더 큰 수"를 모든 원소에 대해 구하려면, 단순하게 하면 O(N^2)이다. 아직 답을 찾지 못한 원소들을 스택에 쌓아 두면 O(N)이 된다.

```python
def next_greater(values):
    answer = [-1] * len(values)
    waiting = []                                   # 답을 기다리는 인덱스 (값이 줄어드는 순서)
    for index, value in enumerate(values):
        while waiting and values[waiting[-1]] < value:
            answer[waiting.pop()] = value          # value 가 그들의 답
        waiting.append(index)
    return answer
```

각 인덱스는 한 번 push되고 많아야 한 번 pop되므로 전체 O(N)이다. 같은 아이디어로 '히스토그램에서 가장 큰 직사각형'(P3-6)도 풀 수 있다.

### 7차시 확인 퀴즈

1. 빈 큐에 1, 2, 3을 넣고 remove를 한 번 한 뒤 4를 넣었다. front와 rear의 값은?
2. 너비 우선 탐색(BFS)에 큐를 쓰는 이유는?

<details>
<summary>정답과 해설</summary>

1. front = 2, rear = 4. 큐의 상태는 [2, 3, 4]이다.
2. 먼저 발견한 정점(시작점에서 가까운 정점)을 먼저 처리해야 거리 순서대로 방문할 수 있기 때문이다(Part 8).

</details>

### Part 3 코딩 테스트

<!-- AUTO:CODING P3-1 P3-2 P3-3 P3-4 P3-5 P3-6 -->
#### [P3-1] 올바른 괄호 문자열 (난이도: 하)

관련 문제: 백준 9012 괄호

'('와 ')'로만 이루어진 문자열 `text`가 올바른 괄호 문자열이면 `'YES'`, 아니면 `'NO'`를 반환하라.
올바른 괄호 문자열은 모든 여는 괄호가 그보다 뒤에 있는 닫는 괄호와 하나씩 짝을 이루는 문자열이다.

| 입력 | 출력 |
|---|---|
| `'(())()'` | `'YES'` |
| `'(()'` | `'NO'` |
| `'())(()'` | `'NO'` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part03_stack_queue_practice.ipynb)에서 `P3-1` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

여는 괄호는 push하고 닫는 괄호가 나오면 pop한다. pop할 것이 없거나 끝났을 때 스택이 남아 있으면 올바르지 않다.
괄호가 한 종류뿐이면 스택 대신 '열린 괄호 개수'를 세는 정수 하나로도 풀 수 있다. 개수가 음수가 되면 실패이다.

</details>

#### [P3-2] 스택 수열 (난이도: 중)

관련 문제: 백준 1874 스택 수열

1부터 N까지의 수를 **오름차순으로** 스택에 push할 수 있고, 아무 때나 pop할 수 있다. pop한 순서대로 적으면 수열이 만들어진다.
수열 `target`(1부터 N까지 수의 순열)을 만들 수 있으면 push는 `'+'`, pop은 `'-'`로 적은 연산 순서를 리스트로 반환하고,
만들 수 없으면 `['NO']`를 반환하라.

| 입력 | 출력 |
|---|---|
| `[4, 3, 6, 8, 7, 5, 2, 1]` | `['+', '+', '+', '+', '-', '-', '+', '+', '-', '+', '+', '-', '-', '-', '-', '-']` |
| `[1, 2, 5, 3, 4]` | `['NO']` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part03_stack_queue_practice.ipynb)에서 `P3-2` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

필요한 수가 나올 때까지 push한 뒤 top이 그 수인지 확인한다. top이 다르면 그 수는 더 아래에 깔려 있어서 꺼낼 수 없다.
각 수는 한 번씩 push되고 pop되므로 O(N)이다.

</details>

#### [P3-3] 후위 표기식 계산 (난이도: 중)

한 자리 정수와 연산자 `+`, `-`, `*`로 이루어진 후위 표기식이 토큰 리스트 `tokens`로 주어진다. 계산 결과(정수)를 반환하라.
`eval()` 함수는 쓰지 말자.

| 입력 | 출력 |
|---|---|
| `['3', '4', '+', '2', '*']` | `14` |
| `['5', '1', '2', '+', '4', '*', '+', '3', '-']` | `14` |
| `['7']` | `7` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part03_stack_queue_practice.ipynb)에서 `P3-3` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

피연산자는 push하고, 연산자를 만나면 두 개를 pop해서 계산한 뒤 결과를 다시 push한다.
**pop 순서**에 주의한다. 먼저 나오는 것이 오른쪽 피연산자이다. `-`에서 순서를 바꾸면 부호가 반대가 된다.

</details>

#### [P3-4] 카드 버리기 (난이도: 중)

관련 문제: 백준 2164 카드2

1번부터 N번까지 카드가 순서대로 쌓여 있다(1번이 맨 위). 카드가 한 장 남을 때까지
'맨 위 카드를 버리고, 그다음 맨 위 카드를 맨 아래로 옮긴다'를 반복한다. 마지막에 남는 카드 번호를 반환하라. (N <= 500,000)

| 입력 | 출력 |
|---|---|
| `6` | `4` |
| `1` | `1` |
| `4` | `4` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part03_stack_queue_practice.ipynb)에서 `P3-4` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
from collections import deque

def last_card(count):
    cards = deque(range(1, count + 1))
    while len(cards) > 1:
        cards.popleft()                  # 맨 위 카드 버리기
        cards.append(cards.popleft())    # 그다음 카드를 맨 아래로
    return cards[0]
```

큐를 그대로 시뮬레이션하면 된다. deque를 쓰면 한 번의 반복이 O(1)이므로 전체 O(N)이다.
`list.pop(0)`을 쓰면 O(N^2)이 되어 N = 500,000에서 시간 초과가 난다. 이 문제의 핵심이 바로 이 점이다.

</details>

#### [P3-5] 오큰수 (다음 큰 수) (난이도: 상)

관련 문제: 백준 17298 오큰수

리스트 `values`의 각 원소에 대해, 오른쪽에 있으면서 그 원소보다 큰 수 중 **가장 왼쪽**에 있는 수를 구하라. 없으면 -1이다.
결과 리스트를 반환하라. (길이 <= 100,000이므로 O(N^2)로는 시간이 부족하다)

| 입력 | 출력 |
|---|---|
| `[3, 5, 2, 7]` | `[5, 7, 7, -1]` |
| `[9, 5, 4, 8]` | `[-1, 8, 8, -1]` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part03_stack_queue_practice.ipynb)에서 `P3-5` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
def next_greater(values):
    answer = [-1] * len(values)
    waiting = []                                  # 답을 기다리는 인덱스들 (값이 줄어드는 순서)
    for index, value in enumerate(values):
        while waiting and values[waiting[-1]] < value:
            answer[waiting.pop()] = value         # value 가 그들의 오큰수
        waiting.append(index)
    return answer
```

단조 스택(monotonic stack) 기법이다. 스택에는 아직 오큰수를 찾지 못한 원소가 값이 줄어드는 순서로 쌓인다.
새 값이 top보다 크면 top의 답이 정해지므로 pop한다. 각 인덱스는 한 번 push되고 많아야 한 번 pop되므로 전체 O(N)이다.

</details>

#### [P3-6] 히스토그램에서 가장 큰 직사각형 (난이도: 상)

관련 문제: 백준 6549 히스토그램에서 가장 큰 직사각형

너비가 1인 막대들의 높이가 리스트 `heights`로 주어진다. 히스토그램 안에 그릴 수 있는 가장 큰 직사각형의 넓이를 반환하라.
(길이 <= 100,000, 높이 <= 10^9)

| 입력 | 출력 |
|---|---|
| `[2, 1, 4, 5, 1, 3, 3]` | `8` |
| `[1000, 1000, 1000, 1000]` | `4000` |
| `[0]` | `0` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part03_stack_queue_practice.ipynb)에서 `P3-6` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

각 막대를 '높이로 쓰는' 가장 넓은 직사각형은 왼쪽과 오른쪽에서 처음 만나는 더 낮은 막대 사이의 구간이다.
스택을 증가 순서로 유지하면 pop되는 순간 오른쪽 경계(현재 index)와 왼쪽 경계(스택의 다음 원소)가 함께 정해진다.
전체 O(N)이다. 분할 정복이나 세그먼트 트리로도 풀 수 있지만 스택 풀이가 가장 짧다.

</details>
<!-- /AUTO -->

---

## 대회에서는 이렇게 나온다

| 유형 | 핵심 | 대표 문제 (백준) |
|---|---|---|
| 스택 기본 구현 | 명령 처리 | 10828 스택, 10845 큐, 10866 덱 |
| 괄호 | 스택 또는 카운터 | 9012 괄호, 4949 균형잡힌 세상 |
| 스택 시뮬레이션 | 가능 여부 판정 | 1874 스택 수열 |
| 큐 시뮬레이션 | deque 필수 | 2164 카드2, 1966 프린터 큐 |
| 단조 스택 | 다음 큰 수, 보이는 탑 | 17298 오큰수, 2493 탑, 6549 히스토그램에서 가장 큰 직사각형 |
| 후위 표기 | 변환과 계산 | 1918 후위 표기식, 1935 후위 표기식2 |

**흔한 실수**

- 큐를 `list.pop(0)`으로 구현해 시간 초과가 난다.
- 후위 표기식 계산에서 pop 순서를 바꿔 뺄셈과 나눗셈의 결과가 뒤집힌다.
- 빈 스택에서 pop하는 경우를 검사하지 않는다.

---

## 이야기: 지하 저장고(Keller)에서 온 이름

![Keller 원리](../assets/illustrations/part03_keller.png)

독일 뮌헨 공과대학의 프리드리히 바우어(Friedrich L. Bauer)와 클라우스 잠멜존(Klaus Samelson)은 1950년대에 수식을 기계어로 번역하는 방법을 연구했다. 괄호가 겹겹이 들어간 식을 왼쪽부터 읽으면서, 아직 처리할 수 없는 연산자를 잠시 쌓아 두었다가 나중에 꺼내 쓰는 방법을 생각해 냈다. 그들은 이것을 '지하 저장고'라는 뜻의 **켈러(Keller)** 원리라고 불렀다. 물건을 쌓아 두면 마지막에 넣은 것을 가장 먼저 꺼내게 되는 지하 창고와 닮았기 때문이다. 두 사람은 1957년 이 방법을 특허로 출원했고, 바우어는 1988년 이 업적으로 IEEE 컴퓨터 개척자상을 받았다.

이 원리는 곧 프로그래밍 언어 ALGOL 60의 번역기(컴파일러)에 쓰였다. 오늘날 모든 프로그래밍 언어가 함수 호출을 처리하는 방식인 **콜 스택**도 같은 원리이다. 함수 안에서 함수를 부르면 돌아올 위치를 스택에 쌓고, 함수가 끝나면 꺼낸다. 재귀 한도를 넘었을 때 나오는 "스택 오버플로(stack overflow)"라는 말도 여기서 왔다.

**AI와 연결하기.** 수식 해석에 쓰인 스택은 오늘날에도 계산기 앱, 스프레드시트 수식, 컴파일러의 구문 분석에 그대로 쓰인다. 대형 언어 모델에게 계산을 시킬 때도, 모델이 직접 셈을 하기보다 식을 프로그램(도구)에 넘겨 계산하게 하는 방법이 널리 쓰인다. 그 도구 안에서는 바우어와 잠멜존의 스택이 일하고 있다.

---

## 정리

- 스택은 LIFO, 큐는 FIFO. 파이썬에서 스택은 리스트, 큐는 deque를 쓴다.
- 스택은 괄호 검사, 후위 표기식, 함수 호출, DFS, 되돌리기에 쓰인다.
- 큐는 BFS, 작업 대기열, 시뮬레이션에 쓰인다.
- 단조 스택은 '다음 큰 수' 유형을 O(N)에 해결한다.

**참고 자료**: K. Samelson, F. L. Bauer, "Sequential Formula Translation", Communications of the ACM 3(2), 1960. / E. W. Dijkstra, "ALGOL 60 translation", 1961 (shunting-yard 알고리즘).
