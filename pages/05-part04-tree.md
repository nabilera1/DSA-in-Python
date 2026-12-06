# 05. Part 4 트리와 힙

**학습 목표**

- 트리의 용어(루트, 부모, 자식, 리프, 차수, 높이)를 정확히 사용할 수 있다.
- 이진 트리의 네 가지 순회 결과를 손으로 구하고 코드로 구현할 수 있다.
- 완전 이진 트리를 리스트에 저장하는 방법과 부모/자식 인덱스 관계를 설명할 수 있다.
- 이진 힙의 삽입(upheap), 최솟값 삭제(downheap), 힙 만들기를 구현하고 시간 복잡도를 설명할 수 있다.

## 이 단원의 자료

<!-- AUTO:LINKS part04 -->
| 학습 자료 | 바로 가기 |
|---|---|
| 실습 노트북 (자동 채점) | [Colab 에서 열기](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part04_tree_practice.ipynb) / [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/notebooks/part04_tree_practice.ipynb) |
| 단계별 시각화 | [tree.html](https://nabilera1.github.io/DSA-in-Python/visualizer/tree.html) / [이진 힙](https://nabilera1.github.io/DSA-in-Python/visualizer/heap.html) |
| 학생 활동지 | [활동지](05-1-part04-worksheet.md) |
| 예상 시험 문제 | [난이도별 문제](05-2-part04-exam.md) |
| 이 단원 소스코드 전체 (zip) | [part04_tree_code.zip](https://github.com/nabilera1/DSA-in-Python/blob/main/downloads/part04_tree_code.zip) |

**이 단원의 소스코드**

| 파일 | 내용 | 보기 | 내려받기 |
|---|---|---|---|
| `binary_heap.py` | [프로그램 4-3, 4-4] 이진 힙 (Binary Heap) - 최소 힙 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part04_tree/binary_heap.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part04_tree/binary_heap.py) |
| `binary_tree.py` | [프로그램 4-1, 4-2] 이진 트리와 네 가지 순회, 높이 계산 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part04_tree/binary_tree.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part04_tree/binary_tree.py) |
| `heapq_priority_queue.py` | [보충 학습 / 대회 필수] heapq 모듈로 우선순위 큐 사용하기 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part04_tree/heapq_priority_queue.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part04_tree/heapq_priority_queue.py) |

> 내려받기: "원본 파일"을 연 뒤 다른 이름으로 저장하거나, zip 파일을 받는다. 모든 코드는 `python 파일명.py`로 바로 실행된다.
<!-- /AUTO -->

---

## 8차시. 트리와 이진 트리의 순회

### 트리의 용어

트리는 사이클이 없는 계층 구조이다. 폴더 구조, 조직도, 대회 대진표가 모두 트리이다.

| 용어 | 뜻 |
|---|---|
| 루트(root) | 부모가 없는 맨 위 노드 |
| 리프(leaf) | 자식이 없는 노드 |
| 차수(degree) | 노드의 자식 수 |
| 깊이(depth) / 높이(height) | 루트에서 노드까지의 거리 / 가장 깊은 노드까지의 층 수 |
| 서브트리 | 어떤 노드와 그 자손들로 이루어진 트리 |

노드가 N개인 트리의 간선 수는 항상 **N - 1**이다. 루트를 뺀 모든 노드가 부모로 가는 간선을 정확히 하나씩 가지기 때문이다.

> 높이를 '노드 수'로 세는지 '간선 수'로 세는지는 책마다 다르다. 이 책의 코드는 원본 교재처럼 노드 수로 센다(노드 하나짜리 트리의 높이 = 1).

### 이진 트리

각 노드의 자식이 최대 두 개(왼쪽, 오른쪽)인 트리이다.

- **포화 이진 트리**: 모든 층이 꽉 찬 트리. 높이가 h이면 노드가 2^h - 1개이다.
- **완전 이진 트리**: 마지막 층을 빼고 꽉 차 있고, 마지막 층은 왼쪽부터 채워진 트리. 리스트에 빈틈없이 저장할 수 있다.

완전 이진 트리를 리스트의 **1번 칸부터** 저장하면

- 노드 i의 왼쪽 자식은 2i, 오른쪽 자식은 2i + 1
- 노드 i의 부모는 i // 2

이다. 파이썬 `heapq`처럼 **0번 칸부터** 저장하면 자식은 2i + 1, 2i + 2, 부모는 (i - 1) // 2이다. 두 방식을 섞어 쓰지 않도록 조심한다.

### 네 가지 순회

```text
              100
            /     \
          200      300
         /   \    /   \
       400  500  600  700
       /
     800
```

| 순회 | 순서 | 결과 |
|---|---|---|
| 전위 (preorder) | 노드 -> 왼쪽 -> 오른쪽 | 100 200 400 800 500 300 600 700 |
| 중위 (inorder) | 왼쪽 -> 노드 -> 오른쪽 | 800 400 200 500 100 600 300 700 |
| 후위 (postorder) | 왼쪽 -> 오른쪽 -> 노드 | 800 400 500 200 600 700 300 100 |
| 레벨 (levelorder) | 위층부터 왼쪽에서 오른쪽 (큐 사용) | 100 200 300 400 500 600 700 800 |

```python
def inorder(self, node, visited=None):
    if visited is None:
        visited = []
    if node is not None:
        self.inorder(node.left, visited)
        visited.append(node.item)          # 방문 시점만 바꾸면 전위/후위가 된다
        self.inorder(node.right, visited)
    return visited
```

> **원본 코드 수정 사항.** 원본 프로그램 4-1은 생성자에서 `self._root`를 만들고, 실제 루트는 `t.root`라는 다른 속성에 저장했다. 동작은 하지만 쓰이지 않는 속성이 남아 혼란을 준다. 레벨 순회의 `list.pop(0)`(O(N))도 `deque.popleft()`(O(1))로 바꾸었다.

**순회의 활용.** 후위 순회는 '자식을 먼저 처리해야 부모를 처리할 수 있는' 일(폴더 크기 계산, 수식 트리 계산, 트리 높이)에 쓴다. 전위 순회는 트리 구조를 복사하거나 저장할 때 쓴다.

### 8차시 확인 퀴즈

1. 전위 순회 결과가 A B D E C, 중위 순회 결과가 D B E A C인 이진 트리의 후위 순회 결과는?
2. 높이가 4인 포화 이진 트리의 노드 수는? (높이는 노드 수 기준)

<details>
<summary>정답과 해설</summary>

1. D E B C A. 전위의 첫 원소 A가 루트이다. 중위에서 A의 왼쪽(D B E)이 왼쪽 서브트리, 오른쪽(C)이 오른쪽 서브트리이다. 왼쪽 서브트리의 루트는 전위에서 다음에 나오는 B이고, 그 자식은 D와 E이다.
2. 2^4 - 1 = 15개.

</details>

---

## 9차시. 이진 힙과 우선순위 큐

### 힙 속성

**최소 힙**은 모든 노드가 자식보다 작거나 같은 완전 이진 트리이다. 그래서 루트가 항상 최솟값이다. 형제 사이의 크기 순서는 정해져 있지 않다. 힙은 '완전히 정렬된' 구조가 아니라 '최솟값만 빨리 꺼낼 수 있는' 구조이다.

| 연산 | 방법 | 시간 |
|---|---|---|
| insert | 맨 끝에 넣고 부모보다 작으면 교환하며 올라감 (upheap) | O(log N) |
| delete_min | 루트를 꺼내고 마지막 원소를 루트로 옮긴 뒤, 더 작은 자식과 교환하며 내려감 (downheap) | O(log N) |
| create_heap | 자식이 있는 마지막 노드(N//2)부터 1번까지 거꾸로 downheap | **O(N)** |

[이진 힙 시각화](https://nabilera1.github.io/DSA-in-Python/visualizer/heap.html)에서 교재의 과일 데이터(90, 80, 70, ...)로 힙을 만들고 삽입과 삭제를 해 보자. 트리 모양과 리스트 저장 모습이 함께 바뀐다.

> **[심화] 힙 만들기가 O(N)인 이유.** 높이 h인 노드는 많아야 h번 내려간다. 높이가 h인 노드는 약 N / 2^(h+1)개이므로 전체 이동 횟수는 N * (1/4 + 2/8 + 3/16 + ...) < N이다. 대부분의 노드가 아래쪽에 있어 짧게 내려가기 때문이다.

### 파이썬의 heapq

```python
import heapq

tasks = []
heapq.heappush(tasks, (3, '숙제'))        # (우선순위, 데이터)
heapq.heappush(tasks, (1, '시험 공부'))
heapq.heappop(tasks)                      # (1, '시험 공부')
```

- `heapq`는 최소 힙만 제공한다. 최대 힙이 필요하면 `-value`를 넣고 꺼낼 때 다시 부호를 바꾼다.
- 튜플을 넣으면 첫 원소(우선순위)로 비교하고, 같으면 다음 원소로 비교한다.

**우선순위 큐는 어디에 쓰이는가.** 운영체제의 작업 스케줄링, 다익스트라 최단 경로(Part 8), 이벤트 시뮬레이션, 상위 K개 고르기, 허프만 부호에 쓰인다.

### 9차시 확인 퀴즈

1. 최소 힙 [_, 10, 15, 20, 35, 45] (1번부터 저장)에 5를 삽입하면 리스트는 어떻게 되는가?
2. 최소 힙에서 최댓값을 찾는 데 걸리는 시간은?

<details>
<summary>정답과 해설</summary>

1. [_, 5, 15, 10, 35, 45, 20]. 5는 6번 칸에 들어간 뒤 부모 20(3번)과 교환하고, 다시 부모 10(1번)과 교환한다.
2. O(N). 최댓값은 리프 중 하나에 있지만 어느 리프인지 알 수 없다. 리프는 약 N/2개이므로 모두 확인해야 한다.

</details>

### Part 4 코딩 테스트

<!-- AUTO:CODING P4-1 P4-2 P4-3 P4-4 P4-5 -->
#### [P4-1] 트리 순회 (난이도: 하)

관련 문제: 백준 1991 트리 순회

이진 트리의 정보가 `[노드, 왼쪽 자식, 오른쪽 자식]` 목록 `edges`로 주어진다. 자식이 없으면 `'.'`이다.
루트는 항상 `'A'`이다. 전위, 중위, 후위 순회 결과를 문자열 세 개의 리스트 `[전위, 중위, 후위]`로 반환하라.

| 입력 | 출력 |
|---|---|
| `[['A', 'B', 'C'], ['B', 'D', '.'], ['C', 'E', 'F'], ['E', '.', '.'], ['F', '.', 'G'], ['D', '.', '.'], ['G', '.', '.']]` | `['ABDCEFG', 'DBAECFG', 'DBEGFCA']` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part04_tree_practice.ipynb)에서 `P4-1` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

세 순회는 '노드를 기록하는 시점'만 다르다. 한 번의 순환 안에서 기록 위치를 세 군데로 나누면 세 결과를 동시에 얻는다.
딕셔너리로 노드 이름에서 자식으로 바로 갈 수 있게 만드는 것이 입력 처리의 핵심이다. O(N)이다.

</details>

#### [P4-2] 최소 힙인지 확인하기 (난이도: 하)

리스트 `values`를 0번 인덱스부터 저장한 완전 이진 트리로 본다(인덱스 i의 자식은 2i+1, 2i+2).
모든 부모가 자식보다 작거나 같으면 `True`, 아니면 `False`를 반환하라. 빈 리스트는 `True`이다.

| 입력 | 출력 |
|---|---|
| `[1, 3, 2, 7, 4]` | `True` |
| `[1, 3, 2, 0]` | `False` |
| `[]` | `True` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part04_tree_practice.ipynb)에서 `P4-2` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
def is_min_heap(values):
    for child in range(1, len(values)):
        parent = (child - 1) // 2          # 0번부터 저장할 때의 부모
        if values[parent] > values[child]:
            return False
    return True
```

모든 자식에 대해 부모와 비교하면 된다. 0번부터 저장할 때 부모는 (i-1)//2이고, 1번부터 저장하면 i//2이다.
교재(1번부터)와 heapq(0번부터)의 인덱스 차이를 확실히 구분하자.

</details>

#### [P4-3] 최소 힙 명령 처리 (난이도: 중)

관련 문제: 백준 1927 최소 힙

정수 명령 리스트 `commands`를 차례로 처리한다. 양수 x이면 힙에 x를 넣고, 0이면 가장 작은 값을 꺼내 출력한다.
힙이 비어 있을 때 0이 오면 0을 출력한다. 출력한 값들의 리스트를 반환하라. (명령 수 <= 200,000)

| 입력 | 출력 |
|---|---|
| `[0, 12345678, 1, 2, 0, 0, 0, 0, 32]` | `[0, 1, 2, 12345678, 0]` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part04_tree_practice.ipynb)에서 `P4-3` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

`heapq`의 push와 pop은 O(log N)이므로 전체 O(N log N)이다. 매번 `min()`과 `remove()`로 처리하면 O(N^2)가 되어 시간 초과가 난다.
교재의 BHeap 클래스로 직접 구현해서 제출해 보는 것도 좋은 연습이다.

</details>

#### [P4-4] 카드 묶음 합치기 (난이도: 중)

관련 문제: 백준 1715 카드 정렬하기

카드 묶음들의 장수가 리스트 `piles`로 주어진다. 두 묶음(A장, B장)을 합치려면 A + B번 비교해야 한다.
묶음을 두 개씩 계속 합쳐 하나로 만들 때 필요한 비교 횟수의 최솟값을 반환하라. 묶음이 하나이면 0이다.

| 입력 | 출력 |
|---|---|
| `[10, 20, 40]` | `100` |
| `[5]` | `0` |
| `[1, 1, 1, 1]` | `8` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part04_tree_practice.ipynb)에서 `P4-4` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

먼저 합친 묶음은 이후 합칠 때마다 비용에 다시 더해진다. 그래서 작은 묶음일수록 먼저 합쳐야 한다(그리디).
이것은 허프만 코드를 만드는 방법과 정확히 같다. 정렬만 한 번 하고 앞에서부터 더하면
합쳐진 묶음이 다른 묶음보다 커질 수 있으므로 틀린다. 반드시 힙을 써야 한다.

</details>

#### [P4-5] 가운데를 말해요 (난이도: 상)

관련 문제: 백준 1655 가운데를 말해요

정수가 하나씩 들어온다. 수가 들어올 때마다 지금까지 들어온 수의 중앙값을 기록하라.
들어온 수가 짝수 개이면 가운데 두 수 중 **작은 수**를 기록한다. 기록 리스트를 반환하라. (수의 개수 <= 100,000)

| 입력 | 출력 |
|---|---|
| `[1, 5, 2, 10, -99, 7, 5]` | `[1, 1, 2, 2, 2, 2, 5]` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part04_tree_practice.ipynb)에서 `P4-5` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

작은 절반을 최대 힙에, 큰 절반을 최소 힙에 넣고 개수를 '왼쪽 = 오른쪽' 또는 '왼쪽 = 오른쪽 + 1'로 유지한다.
그러면 왼쪽 힙의 top이 항상 중앙값이다. 수 하나마다 O(log N)이므로 전체 O(N log N)이다.
매번 정렬하면 O(N^2 log N)이 되어 시간 초과가 난다.

</details>
<!-- /AUTO -->

---

## 대회에서는 이렇게 나온다

| 유형 | 핵심 | 대표 문제 (백준) |
|---|---|---|
| 트리 순회 | 입력을 딕셔너리로 저장 후 순환 | 1991 트리 순회 |
| 순회 결과로 트리 복원 | 전위의 첫 원소 = 루트, 중위에서 좌우 분할 | 2263 트리의 순회 |
| 우선순위 큐 기본 | heapq | 1927 최소 힙, 11279 최대 힙, 11286 절댓값 힙 |
| 그리디 + 힙 | 가장 작은 두 개 합치기 | 1715 카드 정렬하기 |
| 힙 두 개 | 중앙값 유지 | 1655 가운데를 말해요 |
| 지연 삭제 | 두 힙과 개수 기록 | 7662 이중 우선순위 큐 |

**흔한 실수**

- 매번 `min()`과 `remove()`로 최솟값을 꺼내면 O(N^2)이 되어 시간 초과가 난다.
- 교재(1번부터 저장)와 heapq(0번부터 저장)의 인덱스 공식을 섞어 쓴다.
- 트리 입력에서 루트가 항상 1번(또는 'A')이라고 잘못 가정한다. 부모가 없는 노드를 찾아야 하는 문제도 있다.

---

## 이야기: 기말시험 대신 고른 보고서

![허프만 트리](../assets/illustrations/part04_huffman.png)

1951년 MIT의 대학원생 데이비드 허프만(David A. Huffman)은 정보이론 수업에서 기말시험을 보거나 기말 보고서를 내거나 둘 중 하나를 고를 수 있었다. 로버트 파노(Robert Fano) 교수가 낸 보고서 주제는 '가장 효율적인 이진 부호를 찾는 방법'이었다. 교수는 그것이 아직 아무도 풀지 못한 문제이며 자신도 연구 중이라는 사실을 말하지 않았다.

허프만은 몇 달을 매달렸지만 증명에 실패했다. 포기하고 시험공부를 하려고 메모를 쓰레기통에 버리려던 순간, 답이 떠올랐다. 위에서부터 나누는 대신 **가장 드물게 나오는 두 글자를 먼저 묶어 아래에서부터 트리를 쌓으면** 된다는 것이었다. 그는 나중에 "교수도 풀지 못한 문제라는 것을 알았다면 시도조차 하지 않았을 것"이라고 말했다. 1952년 발표된 이 방법이 허프만 부호이고, 오늘날 ZIP, PNG, JPEG 같은 압축 형식 곳곳에 쓰인다. '가장 작은 두 개를 꺼내 합치기'는 바로 우선순위 큐(힙)가 하는 일이다. 코딩 테스트 P4-4 '카드 묶음 합치기'가 같은 원리이다.

힙 자체는 1964년 J. W. J. 윌리엄스(J. W. J. Williams)가 힙 정렬(Part 7)을 발표하면서 처음 소개했다. 같은 해 로버트 플로이드(Robert Floyd)가 O(N) 힙 만들기 방법을 덧붙였다.

**AI와 연결하기.** 트리는 인공지능의 핵심 도구이기도 하다. 2016년 이세돌 9단과 대국한 알파고는 **몬테카를로 트리 탐색(MCTS)** 으로 수를 읽었다. 대형 언어 모델이 문장을 만들 때 쓰는 **빔 서치(beam search)** 는 후보 문장들 가운데 점수가 높은 상위 몇 개만 남긴다. 이렇게 많은 후보 중 상위 K개를 고르는 일은 힙(우선순위 큐)이 잘하는 일이다.

---

## 정리

- 노드 N개인 트리의 간선은 N - 1개이다. 완전 이진 트리는 리스트에 저장한다(1번부터: 자식 2i, 2i+1, 부모 i//2).
- 전위, 중위, 후위 순회는 '방문 시점'만 다르고 모두 O(N)이다. 레벨 순회는 큐를 쓴다.
- 이진 힙은 삽입과 삭제가 O(log N), 힙 만들기가 O(N)이다. 파이썬에서는 heapq를 쓴다.

**참고 자료**: D. A. Huffman, "A Method for the Construction of Minimum-Redundancy Codes", Proceedings of the IRE, 1952. / J. W. J. Williams, "Algorithm 232: Heapsort", Communications of the ACM, 1964.
