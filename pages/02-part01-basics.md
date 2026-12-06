# 02. Part 1 자료구조를 배우기 위한 준비

**학습 목표**

- 자료구조, 추상 데이터 타입(ADT), 알고리즘의 관계를 설명할 수 있다.
- 알고리즘의 시간 복잡도를 빅오(O) 표기법으로 나타내고, 입력 크기에 따른 실행 시간을 어림할 수 있다.
- 자료구조 구현에 필요한 파이썬 문법(클래스, 리스트, lambda)을 사용할 수 있다.
- 순환(재귀) 함수의 기저 사례와 순환 단계를 찾아 작성할 수 있다.

## 이 단원의 자료

<!-- AUTO:LINKS part01 -->
| 학습 자료 | 바로 가기 |
|---|---|
| 실습 노트북 (자동 채점) | [Colab 에서 열기](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part01_basics_practice.ipynb) / [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/notebooks/part01_basics_practice.ipynb) |
| 단계별 시각화 | [recursion.html](https://nabilera1.github.io/DSA-in-Python/visualizer/recursion.html) |
| 학생 활동지 | [활동지](02-1-part01-worksheet.md) |
| 예상 시험 문제 | [난이도별 문제](02-2-part01-exam.md) |
| 이 단원 소스코드 전체 (zip) | [part01_basics_code.zip](https://github.com/nabilera1/DSA-in-Python/blob/main/downloads/part01_basics_code.zip) |

**이 단원의 소스코드**

| 파일 | 내용 | 보기 | 내려받기 |
|---|---|---|---|
| `p1_1_class_student.py` | [프로그램 1-1] 클래스 기초 - 학생(Student) 클래스 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part01_basics/p1_1_class_student.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part01_basics/p1_1_class_student.py) |
| `p1_2_list_operations.py` | [프로그램 1-2] 파이썬 리스트의 기본 연산 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part01_basics/p1_2_list_operations.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part01_basics/p1_2_list_operations.py) |
| `p1_3_random_timing.py` | [프로그램 1-3] 의사 난수 생성과 수행 시간 측정 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part01_basics/p1_3_random_timing.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part01_basics/p1_3_random_timing.py) |
| `p1_4_filter_map_sort.py` | [프로그램 1-4] lambda, filter, map, 그리고 key 를 이용한 정렬 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part01_basics/p1_4_filter_map_sort.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part01_basics/p1_4_filter_map_sort.py) |
| `p1_5_island_tour.py` | [프로그램 1-5] 섬 관광 - 순환(재귀)으로 이진 트리 돌아보기 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part01_basics/p1_5_island_tour.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part01_basics/p1_5_island_tour.py) |
| `complexity_demo.py` | [보충 학습] 시간 복잡도 체감 실험 - 강의 PPT 1.2~1.3절 보충 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part01_basics/complexity_demo.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part01_basics/complexity_demo.py) |
| `recursion_examples.py` | [보충 학습] 순환(재귀)의 대표 예제 모음 - 강의 PPT 1.5절 '순환' 내용 보충 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part01_basics/recursion_examples.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part01_basics/recursion_examples.py) |

> 내려받기: "원본 파일"을 연 뒤 다른 이름으로 저장하거나, zip 파일을 받는다. 모든 코드는 `python 파일명.py`로 바로 실행된다.
<!-- /AUTO -->

---

## 1차시. 자료구조와 시간 복잡도

### 자료구조와 추상 데이터 타입

**자료구조(Data Structure)** 는 데이터를 정돈해 저장한 구성체이다. 정돈하는 목적은 접근, 탐색, 삽입, 삭제 같은 연산을 **효율적으로** 하기 위해서이다. 그래서 자료구조를 설계할 때는 데이터와 그 데이터에 대한 연산을 함께 생각해야 한다.

**추상 데이터 타입(ADT)** 은 "어떤 데이터에 어떤 연산을 할 수 있는가"만 정해 둔 약속이다. '추상'이라는 말은 연산을 **어떻게** 구현하는지는 정하지 않는다는 뜻이다. 자료구조는 ADT를 실제 프로그램으로 구현한 것이다.

| 구분 | 예: 스택 |
|---|---|
| ADT (무엇을) | push(넣기), pop(꺼내기), peek(맨 위 보기), is_empty |
| 자료구조 (어떻게) | 파이썬 리스트의 끝을 top으로 쓰기, 또는 연결 리스트의 head를 top으로 쓰기 |

같은 ADT를 다른 자료구조로 구현할 수 있고, 어떤 구현을 고르느냐에 따라 연산 속도가 달라진다. 이 차이를 비교하는 도구가 시간 복잡도이다.

### 시간 복잡도

실제 실행 시간은 컴퓨터 성능, 언어, 프로그래머의 실력에 따라 달라진다. 그래서 **기본 연산(비교, 대입, 단순 계산)이 몇 번 실행되는지를 입력 크기 N의 함수로** 나타낸다. 이것이 시간 복잡도이다.

- **최악 경우 분석**: 어떤 입력이 와도 이 시간을 넘지 않는다는 상한. 보통 이것을 쓴다.
- **평균 경우 분석**: 입력이 고르게 나온다고 가정한 기댓값.
- **최선 경우 분석**: 가장 빠른 경우. 단독으로는 잘 쓰지 않는다.

### 점근 표기법

N이 충분히 클 때 가장 빨리 커지는 항만 남기고 계수를 버린다. 예를 들어 3N^2 + 5N + 7번 연산하면 O(N^2)이다.

| 표기 | 의미 | 비유 |
|---|---|---|
| O(f(N)) | 많아야 f(N)에 비례 (상한) | "아무리 늦어도 이 정도" |
| Omega(f(N)) | 적어도 f(N)에 비례 (하한) | "아무리 빨라도 이 정도" |
| Theta(f(N)) | 정확히 f(N)에 비례 | 상한과 하한이 같음 |

**대회에서 쓰는 어림 계산.** 파이썬은 단순 연산을 1초에 대략 10^7번 안팎 처리한다고 보고 알고리즘을 고른다(언어 구현과 채점 서버에 따라 차이가 크므로 어림값으로만 쓴다).

| 입력 크기 N | 1초 안에 가능한 복잡도 (파이썬 기준 어림) |
|---|---|
| 10 안팎 | O(N!), O(2^N) |
| 20 안팎 | O(2^N) |
| 500 안팎 | O(N^3) |
| 5,000 안팎 | O(N^2) |
| 100,000 ~ 1,000,000 | O(N log N), O(N) |

`complexity_demo.py`를 실행하면 순차 탐색과 이진 탐색의 비교 횟수 차이를 직접 볼 수 있다. N이 100만이면 순차 탐색은 100만 번, 이진 탐색은 20번이다.

> **[심화]** 빅오의 엄밀한 정의: 어떤 양의 상수 c와 N0가 있어서 N >= N0인 모든 N에 대해 T(N) <= c * f(N)이면 T(N) = O(f(N))이다.

### 1차시 확인 퀴즈

1. 3N^2 + 100N log N + 5의 빅오 표기는?
2. 같은 문제를 푸는 알고리즘 A는 O(N log N), B는 O(N^2)이다. N이 매우 작을 때도 항상 A가 빠른가?

<details>
<summary>정답과 해설</summary>

1. O(N^2). N이 커지면 N^2 항이 N log N 항보다 훨씬 빨리 커진다.
2. 아니다. 빅오는 N이 충분히 클 때의 증가율만 비교한다. 상수 계수 때문에 작은 N에서는 B가 더 빠를 수 있다. 실제로 파이썬의 정렬도 짧은 구간은 O(N^2)인 삽입 정렬로 처리한다.

</details>

---

## 2차시. 자료구조를 위한 파이썬

### 클래스: 데이터와 연산을 하나로

자료구조를 만들 때는 노드(Node), 리스트(List), 트리(Tree)를 모두 클래스로 표현한다. 생성자 `__init__`는 객체가 만들어질 때 한 번 실행되고, `self`는 '지금 만들어지는 바로 그 객체'를 가리킨다.

```python
class Student:
    def __init__(self, name, student_id):
        self.name = name                # 속성 1
        self.student_id = student_id    # 속성 2

    def get_name(self):
        return self.name

best_student = Student('Lee', 101)
print(best_student.get_name())          # Lee
```

> 원본 코드는 매개변수 이름을 `id`로 썼다. `id`는 파이썬 내장 함수 이름이라 함수 안에서 `id()`를 쓸 수 없게 되므로 `student_id`로 바꾸었다.

### 리스트 연산의 비용

파이썬 리스트는 연속된 메모리에 원소를 저장하는 **동적 배열**이다. 연산마다 비용이 다르다는 사실이 이후 모든 단원의 출발점이다.

| 연산 | 예 | 시간 |
|---|---|---|
| 인덱스로 읽기, 쓰기 | `numbers[5]` | O(1) |
| 맨 뒤에 추가, 삭제 | `append`, `pop()` | 평균 O(1) |
| 맨 앞에 추가, 삭제 | `insert(0, x)`, `pop(0)` | O(N) |
| 값으로 찾기 | `x in numbers`, `index(x)` | O(N) |
| 정렬 | `sort()` | O(N log N) |

`pop(0)`이 O(N)인 이유는 맨 앞을 지운 뒤 나머지 원소를 모두 한 칸씩 당겨야 하기 때문이다. 큐를 리스트로 만들 때 이 점이 문제가 된다(Part 3).

### lambda, filter, map, 그리고 key 정렬

```python
numbers = [1, 5, 4, 6, 8, 11, 3, 12]
evens = list(filter(lambda value: value % 2 == 0, numbers))   # [4, 6, 8, 12]
edges = [[0, 1, 8], [7, 2, 2], [5, 3, 10], [1, 4, 5]]
edges.sort(key=lambda edge: edge[2])                          # 세 번째 값(가중치) 기준 정렬
```

`key=`를 이용한 정렬은 Part 8의 크러스컬 알고리즘에서 간선을 가중치 순으로 정렬할 때 그대로 쓰인다.

### 2차시 확인 퀴즈

1. `numbers = [3, 1, 2]`일 때 `numbers.pop(0)`과 `numbers.pop()` 중 리스트가 길수록 느려지는 것은?
2. `sorted(words, key=len)`은 무엇을 기준으로 정렬하는가?

<details>
<summary>정답과 해설</summary>

1. `pop(0)`. 맨 앞 원소를 지우면 뒤의 원소들을 모두 앞으로 당겨야 한다.
2. 단어의 길이. `key`에 넘긴 함수를 각 원소에 적용한 결과로 비교한다. 길이가 같으면 원래 순서를 유지한다(안정 정렬).

</details>

---

## 3차시. 순환(재귀)

**순환(recursion)** 은 함수가 자기 자신을 호출하는 것이다. 올바른 순환 함수에는 두 가지가 반드시 있어야 한다.

1. **기저 사례(base case)**: 더 이상 자신을 호출하지 않고 바로 답을 내는 경우
2. **순환 단계**: 문제를 **더 작은 같은 문제**로 바꾸어 자기 자신을 호출하는 부분

```python
def factorial(number):
    if number <= 1:                       # 기저 사례
        return 1
    return number * factorial(number - 1) # 더 작은 문제
```

### 섬 관광: 순환으로 트리 돌아보기 (프로그램 1-5)

교재의 섬 관광 예제는 다리로 연결된 섬들을 세 가지 코스로 돌아본다. 코드는 세 줄의 **순서만** 다르다.

| 코스 | 순서 | 결과 | 이름 (Part 4) |
|---|---|---|---|
| A | 방문 -> 왼쪽 -> 오른쪽 | H F U N E A T S Z K Y | 전위 순회 |
| B | 왼쪽 -> 방문 -> 오른쪽 | N U F A T E H Z S K Y | 중위 순회 |
| C | 왼쪽 -> 오른쪽 -> 방문 | N U T A E F Z Y K S H | 후위 순회 |

[트리 순회 시각화](https://nabilera1.github.io/DSA-in-Python/visualizer/tree.html)에서 "교재 1-5 섬 관광"을 골라 호출 스택이 쌓였다가 풀리는 모습을 확인해 보자.

### 하노이 탑

원판 n개를 A에서 C로 옮기려면 다음 순서를 따른다.

1. 위의 n-1개를 B로 옮긴다(작은 문제).
2. 가장 큰 원판을 C로 옮긴다.
3. B의 n-1개를 C로 옮긴다(작은 문제).

이동 횟수 T(n) = 2T(n-1) + 1이므로 T(n) = 2^n - 1이다. [순환 시각화](https://nabilera1.github.io/DSA-in-Python/visualizer/recursion.html)에서 원판의 이동과 호출 스택을 함께 볼 수 있다.

### 순환의 함정: 같은 계산의 반복

```python
def fibonacci_naive(index):          # F(n) = F(n-1) + F(n-2)
    if index < 2:
        return index
    return fibonacci_naive(index - 1) + fibonacci_naive(index - 2)
```

fib(5)를 계산하는 동안 fib(1)은 5번, fib(2)는 3번 다시 계산된다. 호출 수는 O(2^n)으로 늘어난다. 한 번 계산한 값을 저장해 두는 **메모이제이션**(`functools.lru_cache`)을 쓰면 O(n)이 된다. 이 아이디어는 나중에 동적 계획법으로 이어진다.

> **대회 팁.** 파이썬의 기본 재귀 깊이 한도는 약 1000이다. 깊이가 수만이 될 수 있으면 `sys.setrecursionlimit(10**6)`을 쓰거나 반복문(직접 만든 스택)으로 바꾼다.

### 3차시 확인 퀴즈

1. 다음 함수의 문제점은? `def count_down(n): print(n); count_down(n - 1)`
2. `power(base, exponent)`를 `power(base, exponent // 2)`의 결과를 이용해 계산하면 호출 횟수는 어떻게 되는가?

<details>
<summary>정답과 해설</summary>

1. 기저 사례가 없어 멈추지 않는다. 재귀 한도를 넘어 `RecursionError`가 발생한다. `if n < 0: return` 같은 종료 조건이 필요하다.
2. 지수가 매번 절반으로 줄어 O(log exponent)번이다. 아래 코딩 테스트 P1-3에서 직접 구현한다.

</details>

### Part 1 코딩 테스트

<!-- AUTO:CODING P1-1 P1-2 P1-3 P1-4 P1-5 -->
#### [P1-1] 최댓값과 그 위치 (난이도: 하)

정수 리스트 `values`가 주어진다. 최댓값과, 최댓값이 **처음** 나오는 인덱스를 `(최댓값, 인덱스)` 튜플로 반환하라.
내장 함수 `max()`, `index()`를 쓰지 말고 반복문으로 직접 구현해 보자. (1 <= 길이 <= 100,000)

| 입력 | 출력 |
|---|---|
| `[3, 9, 2, 9, 1]` | `(9, 1)` |
| `[-5]` | `(-5, 0)` |
| `[-3, -1, -2]` | `(-1, 1)` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part01_basics_practice.ipynb)에서 `P1-1` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
def find_max(values):
    best_value = values[0]          # 첫 원소를 임시 최댓값으로
    best_index = 0
    for index in range(1, len(values)):
        if values[index] > best_value:   # '>' 이므로 같은 값이면 처음 위치가 유지됨
            best_value = values[index]
            best_index = index
    return (best_value, best_index)
```

첫 원소를 임시 최댓값으로 두고 나머지를 한 번씩 비교한다. 비교 횟수는 N-1번이므로 O(N)이다.
`>=`로 쓰면 같은 값이 나올 때마다 위치가 바뀌어 '마지막' 위치가 답이 되므로 주의한다.

</details>

#### [P1-2] 순환으로 회문 판정 (난이도: 하)

문자열 `text`가 앞에서 읽으나 뒤에서 읽으나 같으면 `True`, 아니면 `False`를 반환하라.
**반복문 없이 순환(재귀)으로** 구현해 보자. 빈 문자열과 한 글자 문자열은 회문이다.
힌트: 첫 글자와 마지막 글자가 같고, 가운데 부분 `text[1:-1]`도 회문이면 회문이다.

| 입력 | 출력 |
|---|---|
| `'level'` | `True` |
| `'abca'` | `False` |
| `''` | `True` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part01_basics_practice.ipynb)에서 `P1-2` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
def is_palindrome(text):
    if len(text) <= 1:                 # 기저 사례
        return True
    if text[0] != text[-1]:
        return False
    return is_palindrome(text[1:-1])   # 양 끝을 떼어낸 더 작은 문제
```

매번 양 끝 두 글자를 비교하고 문제 크기를 2씩 줄인다. 호출 횟수는 약 N/2번이다.
슬라이싱 `text[1:-1]`이 새 문자열을 만들기 때문에 전체 시간은 O(N^2)가 된다.
인덱스 두 개(left, right)를 매개변수로 넘기면 O(N)으로 줄일 수 있다.

</details>

#### [P1-3] 빠른 거듭제곱 (분할 정복) (난이도: 중)

관련 문제: 백준 1629 곱셈

`base`의 `exponent`제곱을 `mod`로 나눈 나머지를 반환하라. `exponent`는 최대 10^18이므로
`exponent`번 곱하면 끝나지 않는다. 내장 함수 `pow(base, exponent, mod)`를 쓰지 말고 순환으로 구현하라.
힌트: a^(2k) = (a^k)^2,  a^(2k+1) = (a^k)^2 * a

| 입력 | 출력 |
|---|---|
| `10, 11, 12` | `4` |
| `2, 10, 1000` | `24` |
| `5, 0, 7` | `1` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part01_basics_practice.ipynb)에서 `P1-3` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
def fast_power(base, exponent, mod):
    if exponent == 0:
        return 1 % mod                    # mod 가 1 이면 답은 0
    half = fast_power(base, exponent // 2, mod)
    result = half * half % mod
    if exponent % 2 == 1:                 # 홀수이면 base 를 한 번 더 곱한다
        result = result * base % mod
    return result
```

지수를 절반으로 줄이며 순환하므로 호출 깊이는 log2(10^18), 약 60이다. 시간 복잡도는 O(log N)이다.
`half`를 한 번만 계산해 재사용하는 것이 핵심이다. `fast_power(...) * fast_power(...)`처럼 두 번 호출하면 다시 O(N)이 된다.

</details>

#### [P1-4] 하노이 탑 이동 순서 (난이도: 중)

관련 문제: 백준 11729 하노이 탑 이동 순서

원판 `disks`개가 1번 기둥에 쌓여 있다. 모두 3번 기둥으로 옮기는 **최소 이동 순서**를
`(출발 기둥, 도착 기둥)` 튜플의 리스트로 반환하라. 작은 원판 위에 큰 원판을 놓을 수 없다.

| 입력 | 출력 |
|---|---|
| `1` | `[(1, 3)]` |
| `2` | `[(1, 2), (1, 3), (2, 3)]` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part01_basics_practice.ipynb)에서 `P1-4` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

이동 횟수를 T(n)이라 하면 T(n) = 2T(n-1) + 1, T(0) = 0이므로 T(n) = 2^n - 1이다.
작은 문제 두 개와 한 번의 이동으로 큰 문제를 푸는 순환 구조가 가장 잘 드러나는 예이다.

</details>

#### [P1-5] 부분수열의 합 (난이도: 상)

관련 문제: 백준 1182 부분수열의 합

정수 리스트 `values`(길이 1 이상 20 이하)에서 원소를 하나 이상 골라 만든 부분수열 중
합이 `target`인 것의 개수를 반환하라. 같은 값이라도 위치가 다르면 다른 원소로 센다.

| 입력 | 출력 |
|---|---|
| `[-7, -3, -2, 5, 8], 0` | `1` |
| `[1, 1, 1], 2` | `3` |
| `[0, 0], 0` | `3` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part01_basics_practice.ipynb)에서 `P1-5` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
def count_subsets(values, target):
    size = len(values)

    def explore(index, total):
        if index == size:                       # 모든 원소에 대해 결정을 마쳤으면
            return 1 if total == target else 0
        return (explore(index + 1, total + values[index])    # 고른다
                + explore(index + 1, total))                 # 안 고른다

    count = explore(0, 0)
    return count - 1 if target == 0 else count  # 아무것도 고르지 않은 경우(합 0)는 제외
```

각 원소마다 '고른다/안 고른다' 두 갈래로 나뉘므로 전체 경우의 수는 2^N이고 시간 복잡도는 O(2^N)이다.
N이 20이면 약 100만 가지라 충분히 빠르다. 공집합의 합은 0이므로 target이 0일 때는 1을 빼야 한다.
대회에서 흔히 틀리는 부분이다.

</details>
<!-- /AUTO -->

---

## 대회에서는 이렇게 나온다

| 유형 | 핵심 | 대표 문제 (백준) |
|---|---|---|
| 시간 복잡도 판단 | 입력 크기를 보고 알고리즘을 고른다 | 모든 문제의 첫 단계 |
| 단순 순환 | 기저 사례와 작은 문제 찾기 | 10872 팩토리얼, 10870 피보나치 수 5 |
| 하노이 탑 | 2^n - 1과 이동 순서 출력 | 11729 하노이 탑 이동 순서 |
| 분할 정복 거듭제곱 | 지수를 절반으로 | 1629 곱셈 |
| 완전 탐색(부분집합) | 고른다/안 고른다 두 갈래 | 1182 부분수열의 합 |

**흔한 실수**

- 출력이 많을 때 `print`를 반복하면 느리다. 결과를 리스트에 모아 `'\n'.join(...)`으로 한 번에 출력하거나 `sys.stdout.write`를 쓴다.
- 입력이 많을 때는 `input()` 대신 `sys.stdin.readline`을 쓴다.
- 재귀 깊이 한도(약 1000)를 넘으면 `RecursionError`가 난다.

---

## 이야기: 세 줄짜리 코드와 우주의 나이

![하노이 탑](../assets/illustrations/part01_hanoi.png)

1883년 프랑스의 수학자 에두아르 뤼카(Edouard Lucas)는 '하노이 탑' 퍼즐을 소개하며 전설 하나를 덧붙였다. 어느 사원에서 승려들이 64개의 황금 원판을 옮기고 있는데, 일이 끝나면 세상이 끝난다는 것이다. 걱정할 필요는 없다. 2^64 - 1번, 약 1800경 번을 옮겨야 하므로 1초에 한 번씩 옮겨도 5800억 년이 넘게 걸린다. 순환으로 쓰면 단 세 줄인 코드가 우주의 나이보다 오래 걸릴 수 있다는 것, 이것이 시간 복잡도를 배우는 이유이다.

빅오 표기법을 컴퓨터 과학에 널리 퍼뜨린 사람은 스탠퍼드 대학의 도널드 커누스(Donald Knuth)이다. 그는 1976년 논문 "Big Omicron and Big Omega and Big Theta"에서 O, Omega, Theta를 지금과 같은 뜻으로 쓰자고 제안했다. 그가 1968년부터 쓰고 있는 『The Art of Computer Programming』은 지금도 집필이 이어지고 있다.

**AI와 연결하기.** 오늘날 대형 언어 모델의 핵심인 트랜스포머(Vaswani 외, 2017, "Attention Is All You Need")의 셀프 어텐션은 길이 N인 문장에서 모든 단어 쌍을 비교하므로 계산량이 O(N^2)이다. 문맥 길이를 두 배로 늘리면 어텐션 계산은 네 배가 된다. 그래서 더 긴 문맥을 다루기 위한 연구가 지금도 활발하다. 자료구조 시간에 배우는 O(N^2)이 최신 AI 연구의 한가운데에 있는 셈이다.

---

## 정리

- 자료구조 = 데이터 + 연산. ADT는 '무엇을', 자료구조는 '어떻게'.
- 시간 복잡도는 기본 연산 횟수를 N의 함수로 나타낸 것이고, 보통 최악 경우의 빅오로 쓴다.
- 파이썬 리스트에서 맨 뒤 연산은 O(1), 맨 앞 연산은 O(N)이다.
- 순환 = 기저 사례 + 더 작은 같은 문제. 같은 계산이 반복되면 메모이제이션을 쓴다.

**참고 자료**: D. E. Knuth, "Big Omicron and Big Omega and Big Theta", SIGACT News, 1976. / A. Vaswani 외, "Attention Is All You Need", NeurIPS 2017.
