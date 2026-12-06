# 06. Part 5 탐색 트리

**학습 목표**

- 이진 탐색의 원리와 경계 처리를 이해하고, lower bound와 매개변수 탐색에 응용할 수 있다.
- 이진 탐색 트리(BST)의 탐색, 삽입, 삭제(세 가지 경우)를 구현할 수 있다.
- BST의 성능이 트리 높이에 달려 있음을 설명하고, AVL 트리의 네 가지 회전을 적용할 수 있다.
- 2-3 트리, 레드-블랙 트리, B-트리가 필요한 이유와 쓰이는 곳을 설명할 수 있다.

## 이 단원의 자료

<!-- AUTO:LINKS part05 -->
| 학습 자료 | 바로 가기 |
|---|---|
| 실습 노트북 (자동 채점) | [Colab 에서 열기](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part05_search_tree_practice.ipynb) / [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/notebooks/part05_search_tree_practice.ipynb) |
| 단계별 시각화 | [bst-avl.html](https://nabilera1.github.io/DSA-in-Python/visualizer/bst-avl.html) |
| 학생 활동지 | [활동지](06-1-part05-worksheet.md) |
| 예상 시험 문제 | [난이도별 문제](06-2-part05-exam.md) |
| 이 단원 소스코드 전체 (zip) | [part05_search_tree_code.zip](https://github.com/nabilera1/DSA-in-Python/blob/main/downloads/part05_search_tree_code.zip) |

**이 단원의 소스코드**

| 파일 | 내용 | 보기 | 내려받기 |
|---|---|---|---|
| `avl.py` | [프로그램 5-3, 5-4] AVL 트리 - 스스로 균형을 잡는 이진 탐색 트리 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part05_search_tree/avl.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part05_search_tree/avl.py) |
| `binary_search.py` | [보충 학습 / 대회 필수] 이진 탐색 - 강의 PPT 5.1절 보충 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part05_search_tree/binary_search.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part05_search_tree/binary_search.py) |
| `bst.py` | [프로그램 5-1, 5-2] 이진 탐색 트리 (Binary Search Tree, BST) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part05_search_tree/bst.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part05_search_tree/bst.py) |

> 내려받기: "원본 파일"을 연 뒤 다른 이름으로 저장하거나, zip 파일을 받는다. 모든 코드는 `python 파일명.py`로 바로 실행된다.
<!-- /AUTO -->

---

## 10차시. 이진 탐색과 이진 탐색 트리

### 이진 탐색

정렬된 리스트에서 가운데 값과 비교해 탐색 범위를 절반씩 줄인다. 원소가 100만 개여도 약 20번이면 끝난다(O(log N)).

```python
def binary_search(values, target):
    low, high = 0, len(values) - 1          # 닫힌 구간 [low, high]
    while low <= high:
        mid = (low + high) // 2
        if values[mid] == target:
            return mid
        if values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
```

이진 탐색은 개념은 쉽지만 경계 처리에서 실수가 잦다. 커누스는 『The Art of Computer Programming』에서 이진 탐색의 아이디어는 1946년에 처음 발표되었지만 모든 크기의 리스트에서 올바르게 동작하는 버전은 1962년에야 나왔다고 적었다. **구간 표현 하나를 정해 일관되게 쓰는 것**이 핵심이다.

| 용도 | 파이썬 | 의미 |
|---|---|---|
| lower bound | `bisect.bisect_left(values, x)` | x 이상이 처음 나오는 위치 |
| upper bound | `bisect.bisect_right(values, x)` | x 초과가 처음 나오는 위치 |
| x의 개수 | `bisect_right - bisect_left` | 정렬된 리스트에서 같은 값의 개수 |

**매개변수 탐색.** "조건을 만족하는 가장 큰 H"를 찾는 문제에서, H가 작을수록 조건을 잘 만족하는 **단조성**이 있으면 H를 이진 탐색할 수 있다(P5-4 나무 자르기).

### 이진 탐색 트리(BST)

모든 노드에 대해 **왼쪽 서브트리의 키 < 노드의 키 < 오른쪽 서브트리의 키**가 성립하는 이진 트리이다. 그래서 중위 순회하면 키가 오름차순으로 나온다.

- **탐색**: 찾는 키가 작으면 왼쪽, 크면 오른쪽으로 내려간다.
- **삽입**: 탐색하다가 빈자리(None)를 만나면 그 자리에 넣는다.
- **삭제**: 세 가지 경우가 있다.

| 경우 | 처리 |
|---|---|
| 자식 0개 | 그냥 삭제한다(부모가 None을 가리킴) |
| 자식 1개 | 자식이 내 자리를 대신한다 |
| 자식 2개 | **중위 후속자**(오른쪽 서브트리의 최솟값)를 내 자리로 옮긴다 |

```python
target = node                            # 자식 2개인 경우
node = self._minimum(target.right)       # 중위 후속자
node.right = self._del_min(target.right) # 후속자를 원래 자리에서 떼어 냄
node.left = target.left
```

> **원본 코드 수정 사항.** 원본 프로그램 5-1의 삽입 함수에는 `n.vlaue = value`라는 오타가 있다. 이미 있는 키를 다시 넣으면 값이 갱신되어야 하는데, `vlaue`라는 새 속성이 만들어질 뿐 **오류 메시지도 나지 않는다.** 이런 버그는 테스트 없이는 찾기 어렵다. 이 책의 `tests/test_all.py`는 BST를 파이썬 dict와 무작위로 비교해 이런 오류를 잡아낸다.

**BST의 약점.** 모든 연산이 O(높이)인데, 높이는 넣는 순서에 따라 달라진다. 키를 1, 2, 3, ..., N 순서로 넣으면 한쪽으로만 자라 높이가 N이 되고, 연결 리스트와 다를 바 없어진다(O(N)). [BST/AVL 시각화](https://nabilera1.github.io/DSA-in-Python/visualizer/bst-avl.html)에서 "정렬된 키 1~10 넣기"를 눌러 확인해 보자.

### 10차시 확인 퀴즈

1. 빈 BST에 50, 30, 70, 20, 40, 60, 80을 차례로 넣은 뒤 30을 삭제하면 30의 자리에 오는 키는? (중위 후속자 방식)
2. 정렬된 리스트 [1, 3, 3, 3, 5]에서 `bisect_left(values, 3)`과 `bisect_right(values, 3)`의 값은?

<details>
<summary>정답과 해설</summary>

1. 40. 30은 자식이 둘(20, 40)이므로 오른쪽 서브트리의 최솟값 40이 그 자리로 온다.
2. 1과 4. 3이 처음 나오는 위치는 1이고, 3보다 큰 값이 처음 나오는 위치는 4이다. 차이 3이 3의 개수이다.

</details>

---

## 11차시. AVL 트리

### 균형 인수와 네 가지 회전

1962년 아델슨-벨스키(Adelson-Velsky)와 란디스(Landis)가 발표한 AVL 트리는 **모든 노드에서 왼쪽과 오른쪽 서브트리의 높이 차이가 1 이하**가 되도록 유지한다. 이 조건 덕분에 높이가 항상 O(log N)이다.

**균형 인수** bf = (왼쪽 높이) - (오른쪽 높이). 삽입이나 삭제 후 bf가 2 또는 -2인 노드가 생기면 회전한다.

| 경우 | 조건 | 처리 |
|---|---|---|
| LL | bf(n) > 1, bf(n.left) >= 0 | n을 오른쪽으로 회전 |
| LR | bf(n) > 1, bf(n.left) < 0 | n.left를 왼쪽으로 회전한 뒤 n을 오른쪽으로 회전 |
| RR | bf(n) < -1, bf(n.right) <= 0 | n을 왼쪽으로 회전 |
| RL | bf(n) < -1, bf(n.right) > 0 | n.right를 오른쪽으로 회전한 뒤 n을 왼쪽으로 회전 |

```text
오른쪽 회전 (rotate_right)
        n                 x
       / \               / \
      x   C     ==>     A   n
     / \                   / \
    A   B                 B   C
```

회전해도 중위 순서(A < x < B < n < C)는 그대로 유지된다. 그래서 BST 속성이 깨지지 않는다. 회전 후에는 **아래로 내려간 n의 높이를 먼저**, 새 루트 x의 높이를 나중에 갱신해야 한다.

키를 1부터 10까지 차례로 넣으면 BST의 높이는 10이지만, AVL 트리의 높이는 4이다. 키 2만 개를 차례로 넣어도 AVL 트리의 높이는 15이다(코딩 테스트 P5-5).

### 11차시 확인 퀴즈

1. 빈 AVL 트리에 30, 10, 20을 차례로 넣으면 어떤 회전이 일어나고, 루트는 무엇이 되는가?
2. AVL 트리에서 노드마다 추가로 저장하는 정보는?

<details>
<summary>정답과 해설</summary>

1. LR 회전. 30의 bf가 2이고 왼쪽 자식 10의 bf가 -1이다. 10을 왼쪽으로 회전한 뒤 30을 오른쪽으로 회전하면 20이 루트가 된다.
2. 높이(또는 균형 인수). 이 값으로 회전이 필요한지 판단한다.

</details>

---

## 12차시. 2-3 트리, 레드-블랙 트리, B-트리 (개념)

| 트리 | 아이디어 | 쓰이는 곳 |
|---|---|---|
| 2-3 트리 | 노드가 키를 1개 또는 2개 가지며, 모든 리프의 깊이가 같다. 넘치면 가운데 키를 위로 올려 쪼갠다 | 균형 트리의 원리를 이해하는 모델 |
| 레드-블랙 트리 | 2-3 트리를 이진 트리로 표현. 노드마다 색 1비트를 둔다. 루트에서 모든 빈자리까지 검정 노드 수가 같다 | Java TreeMap, C++ std::map, 리눅스 커널 스케줄러 |
| 좌편향 레드-블랙 트리 | 빨강 링크를 왼쪽에만 허용해 구현을 단순화 (Sedgewick, 2008) | 교육용, 간결한 구현 |
| B-트리 | 노드 하나에 수백 개의 키를 담는 다진 탐색 트리. 트리가 매우 낮다 | 데이터베이스 인덱스, 파일 시스템 |

B-트리가 데이터베이스에 쓰이는 이유는 디스크(또는 SSD)가 한 번 읽을 때 큰 블록을 통째로 가져오기 때문이다. 노드 하나를 블록 하나 크기로 만들면, 수십억 개의 키도 서너 번의 읽기로 찾을 수 있다.

> **[심화] 파이썬에는 왜 균형 트리가 없을까?** 파이썬 표준 라이브러리에는 TreeMap 같은 균형 탐색 트리가 없다. 대신 정렬된 리스트와 `bisect`(삽입은 O(N)이지만 메모리 이동이 빨라 실제로는 꽤 빠르다), dict, heapq를 조합해 쓴다. 대회에서 순서가 있는 집합이 꼭 필요하면 세그먼트 트리나 펜윅 트리를 직접 구현하기도 한다.

### Part 5 코딩 테스트

<!-- AUTO:CODING P5-1 P5-2 P5-3 P5-4 P5-5 -->
#### [P5-1] 이진 탐색 구현 (난이도: 하)

오름차순으로 정렬되어 있고 중복이 없는 리스트 `values`에서 `target`의 인덱스를 반환하라. 없으면 -1을 반환한다.
`in`, `index()`, `bisect` 없이 반복문으로 구현하라.

| 입력 | 출력 |
|---|---|
| `[1, 3, 5, 7, 9], 7` | `3` |
| `[1, 3, 5, 7, 9], 4` | `-1` |
| `[], 1` | `-1` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part05_search_tree_practice.ipynb)에서 `P5-1` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

닫힌 구간 [low, high]를 쓸 때는 `while low <= high`, `low = mid + 1`, `high = mid - 1`을 한 묶음으로 기억한다.
구간 표현을 섞으면 무한 루프나 경계 오류가 생긴다. 시간 O(log N)이다.

</details>

#### [P5-2] 숫자 카드 개수 세기 (난이도: 중)

관련 문제: 백준 10816 숫자 카드 2

카드에 적힌 정수 리스트 `cards`와 질문 리스트 `queries`가 주어진다. 각 질문의 수가 적힌 카드가 몇 장인지를 리스트로 반환하라.
(카드와 질문 모두 최대 100,000개) 정렬 + 이진 탐색으로 풀어 보고, 딕셔너리로도 풀어 보자.

| 입력 | 출력 |
|---|---|
| `[6, 3, 2, 10, 10, 10, -10, -10, 7, 3], [10, 9, -5, 2, 3, 4, 5, -10]` | `[3, 0, 0, 1, 2, 0, 0, 2]` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part05_search_tree_practice.ipynb)에서 `P5-2` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
import bisect

def count_cards(cards, queries):
    ordered = sorted(cards)
    answer = []
    for query in queries:
        left = bisect.bisect_left(ordered, query)     # query 이상인 첫 위치
        right = bisect.bisect_right(ordered, query)   # query 초과인 첫 위치
        answer.append(right - left)
    return answer
```

정렬된 리스트에서 같은 값은 연속해서 놓인다. 그 구간의 시작(lower bound)과 끝(upper bound)을 이진 탐색으로 찾으면
개수는 두 위치의 차이이다. 정렬 O(N log N)에 질문마다 O(log N)이 든다.
`collections.Counter`로 세면 평균 O(N + M)이다. 질문마다 `cards.count(query)`를 쓰면 O(NM)이라 시간 초과가 난다.

</details>

#### [P5-3] 이진 탐색 트리의 후위 순회 (난이도: 중)

관련 문제: 백준 5639 이진 검색 트리 (응용)

서로 다른 정수 `keys`를 주어진 순서대로 빈 이진 탐색 트리에 삽입한다. 완성된 트리를 후위 순회한 결과를 리스트로 반환하라.
(키가 정렬된 순서로 들어오면 트리가 한쪽으로 치우친다. 키는 최대 3,000개)

| 입력 | 출력 |
|---|---|
| `[50, 30, 24, 5, 28, 45, 98, 52, 60]` | `[5, 28, 24, 45, 30, 60, 52, 98, 50]` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part05_search_tree_practice.ipynb)에서 `P5-3` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

정렬된 키 3,000개를 넣으면 트리 높이가 3,000이 된다. 재귀로 순회하면 파이썬 기본 재귀 한도(약 1,000)를 넘으므로
삽입과 순회를 모두 반복문으로 작성했다. 높이가 N인 최악의 경우 삽입만으로 O(N^2), 약 450만 번의 비교가 필요하다.
키가 10만 개라면 50억 번이 되어 사실상 끝나지 않는다. 이 문제를 풀어 보면 균형 트리(AVL)가 왜 필요한지 몸으로 느낄 수 있다.
스택에 (노드, 확장 여부)를 넣는 방식은 재귀를 반복문으로 바꾸는 표준 기법이다.

</details>

#### [P5-4] 나무 자르기 (매개변수 탐색) (난이도: 중)

관련 문제: 백준 2805 나무 자르기

나무들의 높이 `heights`가 주어진다. 절단기 높이를 H로 정하면 H보다 높은 나무는 H 위의 부분이 잘려 나온다.
잘려 나온 길이의 합이 `need` 이상이 되는 H의 최댓값을 반환하라. (나무 <= 100,000그루, 높이 <= 10^9)

| 입력 | 출력 |
|---|---|
| `[20, 15, 10, 17], 7` | `15` |
| `[4, 42, 40, 26, 46], 20` | `36` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part05_search_tree_practice.ipynb)에서 `P5-4` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

H가 낮을수록 얻는 나무가 많아지는 **단조성**이 있으므로 "조건을 만족하는 가장 큰 H"를 이진 탐색으로 찾을 수 있다.
이것을 매개변수 탐색(parametric search)이라 한다. 확인 한 번에 O(N)이고 log(10^9), 약 30번 반복하므로 O(N log M)이다.

</details>

#### [P5-5] AVL 트리 직접 구현하기 (난이도: 상)

서로 다른 정수 `keys`를 차례로 빈 **AVL 트리**에 삽입한 뒤, 트리를 전위 순회한 결과와 트리의 높이(노드 수 기준)를
`[전위 순회 리스트, 높이]`로 반환하라. 교재의 회전 규칙(LL, RR, LR, RL)을 그대로 따른다.

| 입력 | 출력 |
|---|---|
| `[10, 20, 30]` | `[[20, 10, 30], 2]` |
| `[30, 10, 20]` | `[[20, 10, 30], 2]` |
| `[75, 80, 85, 20, 10, 50, 30, 40, 70, 90]` | `[[75, 40, 20, 10, 30, 50, 70, 85, 80, 90], 4]` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part05_search_tree_practice.ipynb)에서 `P5-5` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

삽입한 뒤 순환에서 돌아오는 길에 각 노드의 높이를 갱신하고 균형 인수가 2 또는 -2이면 회전한다.
정렬된 키 20,000개를 넣어도 AVL 트리의 높이는 15에 불과하다. 그래서 재귀 깊이와 시간 모두 문제가 없다.
P5-3에서 한쪽으로 치우친 BST와 비교해 보자. 같은 입력인데 높이가 20,000에서 15로 줄어든다.

</details>
<!-- /AUTO -->

---

## 대회에서는 이렇게 나온다

| 유형 | 핵심 | 대표 문제 (백준) |
|---|---|---|
| 이진 탐색 기본 | 정렬 후 탐색, 또는 set | 1920 수 찾기 |
| lower/upper bound | bisect | 10816 숫자 카드 2 |
| 매개변수 탐색 | 단조성 + 이진 탐색 | 1654 랜선 자르기, 2805 나무 자르기, 2110 공유기 설치 |
| BST 성질 | 전위 순회로 트리 복원 | 5639 이진 검색 트리 |
| 순서 있는 집합 | 정렬 리스트 + bisect, 또는 힙 두 개 | 7662 이중 우선순위 큐 |

**흔한 실수**

- `while low <= high`와 `while low < high`, `high = mid`와 `high = mid - 1`을 섞어 써서 무한 루프에 빠진다.
- 정렬된 입력이 들어와 BST가 한쪽으로 치우쳐 재귀 한도를 넘거나 시간 초과가 난다.

---

## 이야기: 빨강과 검정은 어디서 왔을까

![레드-블랙 트리](../assets/illustrations/part05_redblack.png)

레드-블랙 트리의 원래 이름은 '대칭 이진 B-트리'였다. 1972년 루돌프 바이어(Rudolf Bayer)가 고안했다. 바이어는 그보다 앞서 보잉 연구소에서 에드워드 맥크라이트(Edward McCreight)와 함께 B-트리를 발표한 사람이기도 하다. B가 무슨 뜻인지(Boeing인지, Bayer인지, Balanced인지)는 두 사람도 분명히 밝힌 적이 없다고 알려져 있다.

1978년 제록스 파크(Xerox PARC)의 레오니다스 기바스(Leonidas Guibas)와 로버트 세지윅(Robert Sedgewick)이 이 트리를 노드마다 색 하나를 붙이는 방식으로 다시 정리하면서 '레드-블랙'이라는 이름이 붙었다. 이름의 유래에 대해서는 두 가지 이야기가 전해진다. 세지윅은 당시 쓸 수 있던 컬러 레이저 프린터로 뽑았을 때 빨간색이 가장 보기 좋았기 때문이라고 했다. 기바스는 손으로 트리를 그릴 때 쓸 수 있던 펜이 빨간색과 검은색이었기 때문이라고 했다. 세지윅은 2008년에 구현을 훨씬 간단하게 만든 '좌편향 레드-블랙 트리'를 발표했다. 원본 교재가 이 트리를 다루는 이유이다.

AVL 트리는 그보다 앞선 1962년, 소련의 게오르기 아델슨-벨스키와 예브게니 란디스가 발표했다. 최초의 자가 균형 이진 탐색 트리이다.

**AI와 연결하기.** 탐색 트리의 '공간을 반씩 나눈다'는 아이디어는 AI의 **최근접 이웃 탐색**으로 이어진다. 1975년 존 벤틀리(Jon Bentley)의 **k-d 트리**는 여러 차원의 점들을 축마다 번갈아 나누어 저장한다. 이미지나 문장을 숫자 벡터(임베딩)로 바꾼 뒤 '가장 비슷한 것'을 찾는 오늘날의 검색 시스템도 공간을 나누는 같은 발상에서 출발한다. 다만 차원이 매우 높아지면 정확한 트리 탐색이 비효율적이어서 근사 탐색 기법을 함께 쓴다.

---

## 정리

- 이진 탐색은 O(log N)이지만 경계 처리에 주의한다. bisect와 매개변수 탐색은 대회 필수 도구이다.
- BST의 모든 연산은 O(높이)이다. 정렬된 순서로 넣으면 O(N)으로 나빠진다.
- AVL 트리는 회전으로 높이를 O(log N)으로 유지한다. 레드-블랙 트리와 B-트리는 실제 라이브러리와 데이터베이스에 쓰인다.

**참고 자료**: G. M. Adelson-Velsky, E. M. Landis, "An algorithm for the organization of information", 1962. / R. Bayer, E. McCreight, "Organization and Maintenance of Large Ordered Indexes", Acta Informatica, 1972. / L. J. Guibas, R. Sedgewick, "A Dichromatic Framework for Balanced Trees", FOCS 1978. / J. L. Bentley, "Multidimensional binary search trees used for associative searching", CACM 1975.
