# 03. Part 2 연결 리스트

**학습 목표**

- 배열(파이썬 리스트)과 연결 리스트의 장단점을 연산 시간으로 비교할 수 있다.
- 단순 연결 리스트의 삽입, 삭제, 탐색을 구현하고 연결을 바꾸는 순서를 설명할 수 있다.
- 이중 연결 리스트의 더미 노드와 원형 연결 리스트의 last 참조가 왜 편리한지 설명할 수 있다.
- 두 포인터 기법으로 가운데 노드 찾기, 사이클 찾기 문제를 해결할 수 있다.

## 이 단원의 자료

<!-- AUTO:LINKS part02 -->
| 학습 자료 | 바로 가기 |
|---|---|
| 실습 노트북 (자동 채점) | [Colab 에서 열기](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part02_linked_list_practice.ipynb) / [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/notebooks/part02_linked_list_practice.ipynb) |
| 단계별 시각화 | [linked-list.html](https://nabilera1.github.io/DSA-in-Python/visualizer/linked-list.html) |
| 학생 활동지 | [활동지](03-1-part02-worksheet.md) |
| 예상 시험 문제 | [난이도별 문제](03-2-part02-exam.md) |
| 이 단원 소스코드 전체 (zip) | [part02_linked_list_code.zip](https://github.com/nabilera1/DSA-in-Python/blob/main/downloads/part02_linked_list_code.zip) |

**이 단원의 소스코드**

| 파일 | 내용 | 보기 | 내려받기 |
|---|---|---|---|
| `circular_linked_list.py` | [프로그램 2-5, 2-6] 원형 연결 리스트 (Circular Linked List) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part02_linked_list/circular_linked_list.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part02_linked_list/circular_linked_list.py) |
| `doubly_linked_list.py` | [프로그램 2-3, 2-4] 이중 연결 리스트 (Doubly Linked List) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part02_linked_list/doubly_linked_list.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part02_linked_list/doubly_linked_list.py) |
| `josephus.py` | [보충 학습 / 대회 단골] 요세푸스 문제 (Josephus Problem) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part02_linked_list/josephus.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part02_linked_list/josephus.py) |
| `singly_linked_list.py` | [프로그램 2-1, 2-2] 단순 연결 리스트 (Singly Linked List) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part02_linked_list/singly_linked_list.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part02_linked_list/singly_linked_list.py) |

> 내려받기: "원본 파일"을 연 뒤 다른 이름으로 저장하거나, zip 파일을 받는다. 모든 코드는 `python 파일명.py`로 바로 실행된다.
<!-- /AUTO -->

---

## 4차시. 단순 연결 리스트

### 왜 연결 리스트인가

파이썬 리스트(배열)는 원소들이 메모리에 **붙어서** 저장된다. 그래서 k번째 원소를 O(1)에 찾을 수 있지만, 맨 앞이나 중간에 넣고 빼려면 뒤의 원소를 모두 밀거나 당겨야 한다(O(N)).

연결 리스트는 원소를 **흩어서** 저장하고, 각 원소(노드)가 다음 원소의 위치를 기억한다. 그래서 위치를 알고 있으면 넣고 빼는 일은 연결 두어 개만 바꾸면 끝난다(O(1)). 대신 k번째 원소를 찾으려면 처음부터 따라가야 한다(O(N)).

| 연산 | 파이썬 리스트(배열) | 단순 연결 리스트 |
|---|---|---|
| k번째 원소 접근 | O(1) | O(k) |
| 맨 앞 삽입/삭제 | O(N) | O(1) |
| 알고 있는 노드 뒤에 삽입/삭제 | O(N) | O(1) |
| 값으로 탐색 | O(N) | O(N) |

### 노드와 head

```text
head
 |
[pear|*] --> [apple|*] --> [orange|*] --> [cherry|None]
```

```python
class Node:
    def __init__(self, item, link):
        self.item = item      # 데이터
        self.next = link      # 다음 노드 참조
```

### 삽입: 연결을 바꾸는 순서가 핵심

노드 `prev_node` 뒤에 새 노드를 넣는 코드는 한 줄이다.

```python
prev_node.next = self.Node(item, prev_node.next)
```

이 한 줄을 풀어 쓰면 다음 두 단계이다. **순서가 바뀌면 안 된다.**

1. 새 노드가 `prev_node.next`(원래 다음 노드)를 가리킨다.
2. `prev_node`가 새 노드를 가리킨다.

2번을 먼저 하면 원래 다음 노드의 위치를 잃어버려 리스트의 뒷부분이 사라진다. [연결 리스트 시각화](https://nabilera1.github.io/DSA-in-Python/visualizer/linked-list.html)에서 `insert_after(p)`를 눌러 두 단계를 하나씩 확인해 보자.

### 삭제와 탐색

```python
def delete_after(self, prev_node):
    removed = prev_node.next
    prev_node.next = removed.next     # removed 를 건너뛴다
    self.count -= 1
    return removed.item
```

아무도 가리키지 않게 된 노드는 파이썬의 가비지 컬렉터가 메모리에서 정리한다.

> **원본 코드 수정 사항.** 원본 프로그램 2-1은 생성자에서 `self.size = 0`이라는 속성을 만들었다. 그런데 같은 이름의 메서드 `size()`가 있어서 속성이 메서드를 덮어썼다. 그래서 `s.size()`를 호출하면 `TypeError: 'int' object is not callable`이 난다. 이 책의 코드에서는 속성 이름을 `count`로 바꾸었다. 클래스에서 속성과 메서드의 이름이 겹치면 안 된다는 좋은 예이다.

### 4차시 확인 퀴즈

1. 노드가 N개인 단순 연결 리스트에서 마지막 노드를 삭제하는 데 걸리는 시간은? (head만 알고 있다)
2. `insert_front`가 빈 리스트일 때와 아닐 때를 따로 처리하지 않아도 되는 이유는?

<details>
<summary>정답과 해설</summary>

1. O(N). 마지막 노드를 지우려면 그 앞 노드의 `next`를 `None`으로 바꿔야 하는데, 앞 노드를 찾으려면 처음부터 따라가야 한다. tail 참조를 두어도 '마지막의 앞 노드'는 알 수 없다. 그래서 이중 연결 리스트가 필요하다.
2. 빈 리스트이면 `self.head`가 `None`이므로 `Node(item, self.head)`가 곧 `Node(item, None)`이 된다. 두 경우가 같은 코드로 처리된다.

</details>

---

## 5차시. 이중 연결 리스트와 원형 연결 리스트

### 이중 연결 리스트

노드가 `prev`와 `next`를 모두 가진다. 그래서 노드 하나만 알면 그 노드 자신을 O(1)에 삭제할 수 있다.

```text
head <=> [apple] <=> [pear] <=> [orange] <=> tail
(더미)                                      (더미)
```

양 끝에 데이터가 없는 **더미 노드**를 두는 것이 핵심이다. 그러면 모든 실제 노드의 앞과 뒤에 항상 노드가 있다. 그래서 "빈 리스트에 삽입", "맨 앞 삭제" 같은 특수한 경우를 따로 처리할 필요가 없다.

```python
def delete(self, node):
    before, after = node.prev, node.next
    before.next = after
    after.prev = before
```

### 원형 연결 리스트

마지막 노드가 첫 노드를 가리킨다. head 대신 **last** 하나만 기억하면 다음이 모두 O(1)이다.

- 첫 노드: `last.next`
- 맨 앞 삽입: 새 노드를 `last.next` 자리에 끼운다.
- 맨 뒤 삽입: 맨 앞에 삽입한 뒤 `last`를 새 노드로 옮긴다.

원형 구조는 차례가 계속 돌아가는 상황에 잘 맞는다. 운영체제의 라운드 로빈 스케줄링, 보드게임의 차례 넘기기, **요세푸스 문제**가 대표적인 예이다.

### 요세푸스 문제

N명이 원을 이루어 앉아 있고 K번째 사람을 차례로 제거한다. 제거 순서를 구하는 문제이다. N = 7, K = 3이면 순서는 3, 6, 2, 7, 5, 1, 4이다. [시각화](https://nabilera1.github.io/DSA-in-Python/visualizer/linked-list.html)의 "원형 연결 리스트 - 요세푸스 문제" 탭에서 확인할 수 있다.

```python
from collections import deque

def josephus(people, step):
    circle = deque(range(1, people + 1))
    order = []
    while circle:
        circle.rotate(-(step - 1))      # step-1 명을 뒤로 보낸다
        order.append(circle.popleft())  # step 번째 제거
    return order
```

> **[심화]** 마지막 생존자만 필요하면 점화식 J(1) = 0, J(n) = (J(n-1) + K) mod n으로 O(N)에 구할 수 있다(0부터 번호를 매길 때). `josephus.py`에 세 가지 방법이 모두 들어 있다.

### 두 포인터: 느린 포인터와 빠른 포인터

느린 포인터는 1칸, 빠른 포인터는 2칸씩 움직인다.

- 빠른 포인터가 끝에 닿으면 느린 포인터는 **가운데**에 있다.
- 리스트에 **사이클**이 있으면 두 포인터는 언젠가 반드시 만난다(플로이드의 토끼와 거북이 알고리즘).

### 5차시 확인 퀴즈

1. 이중 연결 리스트에서 노드 x를 삭제할 때 바꿔야 하는 참조 두 개는?
2. 원형 연결 리스트에서 노드 수를 세는 반복문이 `while current is not None`이면 어떤 문제가 생기는가?

<details>
<summary>정답과 해설</summary>

1. `x.prev.next = x.next`와 `x.next.prev = x.prev`.
2. 원형이라 `None`을 만나지 않으므로 무한 루프가 된다. 출발 노드로 돌아오면 멈추거나 저장된 개수만큼만 반복해야 한다.

</details>

### Part 2 코딩 테스트

<!-- AUTO:CODING P2-1 P2-2 P2-3 P2-4 P2-5 P2-6 -->
#### [P2-1] 연결 리스트의 길이와 합 (난이도: 하)

연결 리스트의 `head`가 주어진다. 노드 수와 모든 노드 값의 합을 `(노드 수, 합)`으로 반환하라.
빈 리스트(`head`가 `None`)이면 `(0, 0)`이다.

| 입력 | 출력 |
|---|---|
| `[3, 1, 4]` | `(3, 8)` |
| `[]` | `(0, 0)` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part02_linked_list_practice.ipynb)에서 `P2-1` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
def length_and_sum(head):
    count, total = 0, 0
    current = head
    while current is not None:
        count += 1
        total += current.item
        current = current.next
    return (count, total)
```

연결 리스트 순회의 기본형이다. `while current is not None` 조건과 `current = current.next` 이동은 모든 연결 리스트 문제에 쓰인다. O(N)이다.

</details>

#### [P2-2] 연결 리스트 뒤집기 (난이도: 중)

연결 리스트를 **새 노드를 만들지 않고** 뒤집은 뒤, 새로운 `head`를 반환하라.
(연습문제 2-39) 예: 1 -> 2 -> 3 은 3 -> 2 -> 1 이 된다.

| 입력 | 출력 |
|---|---|
| `[1, 2, 3]` | `[3, 2, 1]` |
| `[]` | `[]` |
| `[7]` | `[7]` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part02_linked_list_practice.ipynb)에서 `P2-2` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
def reverse_list(head):
    prev = None
    current = head
    while current is not None:
        following = current.next   # 1) 다음 노드를 잃어버리지 않게 기억
        current.next = prev        # 2) 방향 뒤집기
        prev = current             # 3) 한 칸씩 전진
        current = following
    return prev                    # 마지막 노드가 새 head
```

세 개의 참조(prev, current, following)로 화살표 방향을 하나씩 바꾼다. 추가 메모리 O(1), 시간 O(N)이다.
`following`을 먼저 저장하지 않으면 `current.next`를 바꾸는 순간 나머지 리스트를 잃어버린다.

</details>

#### [P2-3] 가운데 노드 찾기 (한 번만 순회) (난이도: 중)

노드가 1개 이상인 연결 리스트에서 가운데 노드의 값을 반환하라. 노드 수가 N이면 0부터 셀 때 `N // 2`번째 노드이다.
(짝수 개이면 가운데 두 개 중 뒤쪽) 길이를 미리 세지 말고 **한 번의 순회**로 구하라. (연습문제 2-42)

| 입력 | 출력 |
|---|---|
| `[1, 2, 3, 4, 5]` | `3` |
| `[1, 2, 3, 4]` | `3` |
| `[9]` | `9` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part02_linked_list_practice.ipynb)에서 `P2-3` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
def find_middle(head):
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next          # 1칸
        fast = fast.next.next     # 2칸
    return slow.item              # fast 가 끝에 닿을 때 slow 는 가운데
```

빠른 포인터가 2배 속도로 움직이므로 빠른 포인터가 끝에 닿을 때 느린 포인터는 정확히 절반 지점에 있다.
노드 수가 짝수이면 slow가 N/2번째 노드에서 멈춘다. 이 '두 포인터' 기법은 사이클 탐지에도 그대로 쓰인다.

</details>

#### [P2-4] 요세푸스 순열 (난이도: 중)

관련 문제: 백준 1158 요세푸스 문제

1번부터 `people`번까지 원을 이루어 앉아 있다. 순서대로 `step`번째 사람을 제거하는 일을 모두 제거될 때까지 반복한다.
제거되는 순서를 리스트로 반환하라. 원형 연결 리스트 또는 `collections.deque`를 사용해 보자.

| 입력 | 출력 |
|---|---|
| `7, 3` | `[3, 6, 2, 7, 5, 1, 4]` |
| `1, 1` | `[1]` |
| `5, 1` | `[1, 2, 3, 4, 5]` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part02_linked_list_practice.ipynb)에서 `P2-4` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
from collections import deque

def josephus(people, step):
    circle = deque(range(1, people + 1))
    order = []
    while circle:
        circle.rotate(-(step - 1))     # step-1 명을 맨 뒤로 보낸다
        order.append(circle.popleft()) # step 번째 사람 제거
    return order
```

원형 구조는 `deque.rotate`로 간단하게 흉내 낼 수 있다. 한 명을 제거하는 데 O(step)이므로 전체는 O(N*K)이다.
리스트의 `pop(index)`로 구현하면 원소 이동 때문에 O(N^2)이지만, N이 5000 정도이면 둘 다 통과한다.

</details>

#### [P2-5] 정렬된 두 연결 리스트 합치기 (난이도: 상)

오름차순으로 정렬된 두 연결 리스트의 head `first`, `second`가 주어진다. 두 리스트의 노드를 다시 연결하여
하나의 정렬된 연결 리스트를 만들고 그 head를 반환하라. 값이 같으면 `first`의 노드가 앞에 온다. (연습문제 2-37)

| 입력 | 출력 |
|---|---|
| `[1, 3, 5], [2, 3, 6]` | `[1, 2, 3, 3, 5, 6]` |
| `[], [4]` | `[4]` |
| `[], []` | `[]` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part02_linked_list_practice.ipynb)에서 `P2-5` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

합병 정렬의 '합병' 단계와 같다. 더미 노드를 쓰면 결과의 첫 노드를 정하는 특수한 경우가 사라진다.
새 노드를 만들지 않고 연결만 바꾸므로 추가 메모리는 O(1), 시간은 O(N + M)이다.

</details>

#### [P2-6] 사이클 찾기 (난이도: 상)

연결 리스트의 head가 주어진다. 리스트에 사이클이 있으면(어떤 노드를 따라가다 다시 만나면) `True`, 없으면 `False`를 반환하라.
추가 메모리 O(1)로 해결해 보자. (연습문제 2-43, 테스트 입력의 두 번째 값은 사이클이 시작되는 위치이며 -1이면 사이클 없음)

| 입력 | 출력 |
|---|---|
| `[3, 2, 0, 4], 1` | `True` |
| `[1, 2], -1` | `False` |
| `[1], 0` | `True` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part02_linked_list_practice.ipynb)에서 `P2-6` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
def has_cycle(head):
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:          # 같은 '노드 객체'인지 비교 (값 비교 == 가 아님)
            return True
    return False
```

플로이드의 사이클 탐지(토끼와 거북이) 알고리즘이다. 사이클이 없으면 빠른 포인터가 None에 닿고,
사이클이 있으면 두 포인터의 간격이 한 번에 1씩 줄어 반드시 만난다. 시간 O(N), 메모리 O(1)이다.
값이 같은 노드가 여러 개 있을 수 있으므로 `==`가 아니라 `is`로 같은 객체인지 비교해야 한다.

</details>
<!-- /AUTO -->

---

## 대회에서는 이렇게 나온다

파이썬으로 대회를 치를 때 연결 리스트를 직접 만드는 일은 많지 않다. 하지만 **연결 리스트의 사고방식**은 자주 쓰인다.

| 유형 | 핵심 | 대표 문제 (백준) |
|---|---|---|
| 커서가 있는 편집기 | 커서 왼쪽, 오른쪽을 스택 두 개로 표현 (또는 연결 리스트) | 1406 에디터, 5397 키로거 |
| 원형 순서 | deque.rotate 또는 원형 리스트 | 1158 요세푸스 문제, 2346 풍선 터뜨리기 |
| 배열로 만든 연결 리스트 | `next_index[i]`, `prev_index[i]` 배열로 O(1) 삭제 | 삭제가 많은 시뮬레이션 문제 |
| 두 포인터 | 가운데, 사이클, k번째 뒤 노드 | 코딩 테스트 단골 |

**흔한 실수**

- 1406 에디터를 파이썬 리스트의 `insert`와 `pop(index)`로 풀면 O(N^2)이라 시간 초과가 난다. 커서 왼쪽 문자는 스택 하나, 오른쪽 문자는 거꾸로 다른 스택 하나에 담으면 모든 명령이 O(1)이 된다.
- 연결을 바꾸는 순서를 틀려 리스트 뒷부분을 잃어버린다.

---

## 이야기: 첫 인공지능 프로그램이 연결 리스트를 낳았다

![IPL의 연결 리스트](../assets/illustrations/part02_ipl.png)

1955년 말, 카네기 공과대학(지금의 카네기멜런 대학)의 허버트 사이먼(Herbert Simon)과 랜드 연구소의 앨런 뉴얼(Allen Newell), 클리프 쇼(Cliff Shaw)는 수학 정리를 스스로 증명하는 프로그램을 만들고 있었다. 이 프로그램 **Logic Theorist**는 흔히 '첫 인공지능 프로그램'이라고 불린다. 1956년 여름 '인공지능'이라는 말이 처음 쓰인 다트머스 회의에서도 실제로 돌아가는 프로그램을 가져온 팀은 이들뿐이었다.

문제는 데이터였다. 증명 과정에서 만들어지는 식은 길이를 미리 알 수 없고, 계속 붙였다 떼어야 했다. 고정된 크기의 배열로는 감당할 수 없었다. 그래서 이들은 각 칸이 '다음 칸의 주소'를 함께 저장하는 **리스트 처리 언어 IPL(Information Processing Language)** 을 만들었다. 연결 리스트는 이렇게 인공지능을 위해 태어났다. 뉴얼과 사이먼은 이 공로로 1975년 튜링상을 받았다. 2년 뒤 존 매카시(John McCarthy)는 리스트를 언어의 중심에 둔 LISP를 만들었고, LISP는 수십 년 동안 인공지능 연구의 대표 언어가 되었다.

**AI와 연결하기.** 2026년에는 1963년 기술 보고서에 실린 원래의 IPL-V 코드를 새로 만든 해석기로 다시 실행해 Logic Theorist를 70년 만에 '되살린' 연구도 발표되었다(arXiv 2603.13514). 오래된 자료구조 코드가 지금도 실행된다는 사실은, 잘 설계된 자료구조가 얼마나 오래 살아남는지를 보여 준다.

---

## 정리

- 연결 리스트는 '흩어서 저장하고 다음 위치를 기억'한다. 삽입/삭제는 빠르고 임의 접근은 느리다.
- 연결을 바꿀 때는 새 노드가 다음 노드를 먼저 가리키게 한다.
- 이중 연결 리스트의 더미 노드는 특수한 경우를 없앤다. 원형 연결 리스트는 last 하나로 양 끝에 접근한다.
- 두 포인터 기법으로 가운데와 사이클을 O(1) 메모리로 찾는다.

**참고 자료**: A. Newell, H. A. Simon, "The Logic Theory Machine", IRE Transactions on Information Theory, 1956. / J. Shrager, "Executable Archaeology: Reanimating the Logic Theorist from its IPL-V Source", arXiv:2603.13514, 2026.
