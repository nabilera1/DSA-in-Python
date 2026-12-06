# 07. Part 6 해시 테이블

**학습 목표**

- 해시 테이블이 평균 O(1)에 탐색할 수 있는 원리와 해시 함수의 조건을 설명할 수 있다.
- 충돌을 해결하는 개방 주소 방식(선형 조사, 이차 조사, 랜덤 조사, 이중 해싱)과 체이닝을 비교할 수 있다.
- 개방 주소 방식에서 삭제 표시가 필요한 이유를 설명할 수 있다.
- 파이썬 dict와 set을 이용해 대회 문제를 효율적으로 해결할 수 있다.

## 이 단원의 자료

<!-- AUTO:LINKS part06 -->
| 학습 자료 | 바로 가기 |
|---|---|
| 실습 노트북 (자동 채점) | [Colab 에서 열기](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part06_hash_practice.ipynb) / [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/notebooks/part06_hash_practice.ipynb) |
| 단계별 시각화 | [hashing.html](https://nabilera1.github.io/DSA-in-Python/visualizer/hashing.html) |
| 학생 활동지 | [활동지](07-1-part06-worksheet.md) |
| 예상 시험 문제 | [난이도별 문제](07-2-part06-exam.md) |
| 이 단원 소스코드 전체 (zip) | [part06_hash_code.zip](https://github.com/nabilera1/DSA-in-Python/blob/main/downloads/part06_hash_code.zip) |

**이 단원의 소스코드**

| 파일 | 내용 | 보기 | 내려받기 |
|---|---|---|---|
| `chaining.py` | [프로그램 6-6 chaining] 폐쇄 주소 방식: 체이닝 (Separate Chaining) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part06_hash/chaining.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part06_hash/chaining.py) |
| `dict_set_in_contest.py` | [보충 학습 / 대회 필수] 파이썬 dict, set 으로 해시 활용하기 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part06_hash/dict_set_in_contest.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part06_hash/dict_set_in_contest.py) |
| `linear_probing.py` | [프로그램 6-1, 6-2] 해시 테이블 - 개방 주소 방식: 선형 조사 (Linear Probing) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part06_hash/linear_probing.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part06_hash/linear_probing.py) |
| `quadratic_probing.py` | [프로그램 6-3, 6-4] 개방 주소 방식: 이차 조사 (Quadratic Probing) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part06_hash/quadratic_probing.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part06_hash/quadratic_probing.py) |
| `random_probing.py` | [프로그램 6-5, 6-6] 개방 주소 방식: 랜덤 조사 (Random Probing) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part06_hash/random_probing.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part06_hash/random_probing.py) |

> 내려받기: "원본 파일"을 연 뒤 다른 이름으로 저장하거나, zip 파일을 받는다. 모든 코드는 `python 파일명.py`로 바로 실행된다.
<!-- /AUTO -->

---

## 13차시. 해시 함수와 개방 주소 방식

### 정렬 없이 O(1)에 찾는 방법

지금까지 배운 탐색은 아무리 빨라도 O(log N)이었다. **해시 테이블**은 키를 **해시 함수**에 넣어 저장할 위치(인덱스)를 곧바로 계산한다. 그래서 평균 O(1)에 삽입, 탐색, 삭제를 할 수 있다.

```text
key = 50  -->  h(50) = 50 % 13 = 11  -->  table[11] 에 저장
```

**좋은 해시 함수의 조건**

1. 계산이 빠르다.
2. 키들을 테이블 전체에 고르게 흩뿌린다.
3. 같은 키에는 항상 같은 값을 낸다.

| 방법 | 식 | 특징 |
|---|---|---|
| 나눗셈 | `key % M` | 가장 단순하다. M은 2의 거듭제곱을 피하고 소수를 쓰는 것이 좋다 |
| 곱셈 | `floor(M * frac(key * A))` | M을 자유롭게 고를 수 있다 |
| 문자열 다항식 | `(c0 * B^(k-1) + c1 * B^(k-2) + ...) % M` | 문자열 해싱, 라빈-카프 문자열 검색 |

### 충돌과 개방 주소 방식

서로 다른 키가 같은 위치로 가는 것을 **충돌**이라 한다. 키의 종류가 칸 수보다 많으면 충돌은 피할 수 없다(비둘기집 원리). **개방 주소 방식**은 충돌이 나면 테이블 안의 다른 빈칸을 정해진 순서로 찾는다.

| 방법 | j번째 조사 위치 | 문제점 |
|---|---|---|
| 선형 조사 | (h(key) + j) % M | 1차 군집화: 찬 칸이 뭉쳐 점점 길어진다 |
| 이차 조사 | (h(key) + j^2) % M | 2차 군집화. 빈칸이 있어도 못 찾을 수 있다 |
| 랜덤 조사 | (h(key) + 난수_j) % M | 2차 군집화 |
| 이중 해싱 | (h(key) + j * d(key)) % M | 군집화가 가장 적다. d(key)는 0이 되면 안 된다 |

교재 예제(키 25, 37, 18, 55, 22, 35, 50, 63, M = 13)를 선형 조사로 넣으면 다음과 같다.

| 인덱스 | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 키 | 50 | 63 |  | 55 |  | 18 |  |  |  | 22 | 35 | 37 | 25 |

50은 h(50) = 11에서 시작해 11, 12가 차 있으므로 0번에 들어간다. [해시 시각화](https://nabilera1.github.io/DSA-in-Python/visualizer/hashing.html)에서 조사 순서를 하나씩 확인해 보자.

### 삭제 표시가 필요한 이유

위 표에서 37(11번)을 삭제하면서 그 칸을 빈칸으로 만들면 어떻게 될까? 50을 찾을 때 h(50) = 11에서 시작하는데 11번이 비어 있으므로 "50은 없다"고 잘못 판단한다. 그래서 개방 주소 방식에서는 삭제한 칸에 **삭제 표시**를 남긴다. 탐색은 삭제 표시를 지나쳐 계속 진행하고, 삽입은 그 칸을 다시 쓸 수 있다.

> **원본 코드 수정 사항.** 원본 프로그램 6-1의 `delete`는 조사 위치를 계산하기 전에 `j`를 먼저 증가시켜 초기 위치 바로 다음 칸을 건너뛰었다. 또 `put`은 삭제 표시를 만나면 그 자리에 바로 저장해서, 같은 키가 뒤쪽 칸에 이미 있으면 키가 두 번 저장되었다. 이 책의 코드는 빈칸을 만날 때까지 같은 키가 있는지 확인한 뒤, 처음 만난 삭제 칸에 저장한다.

### 13차시 확인 퀴즈

1. M = 7인 테이블에 선형 조사로 10, 17, 24를 차례로 넣으면 각각 몇 번 칸에 들어가는가?
2. 이차 조사에서 테이블에 빈칸이 있는데도 삽입에 실패할 수 있는 이유는?

<details>
<summary>정답과 해설</summary>

1. 10 % 7 = 3, 17 % 7 = 3, 24 % 7 = 3이다. 따라서 10은 3번, 17은 4번, 24는 5번 칸에 들어간다. 해시값이 모두 같아 연속으로 밀려난다.
2. j^2 % M이 만드는 위치가 테이블의 모든 칸을 지나지 않을 수 있기 때문이다. M이 소수이고 테이블이 절반 이하로 차 있으면 빈칸을 반드시 찾는다는 성질이 알려져 있다.

</details>

---

## 14차시. 체이닝, 성능 비교, 파이썬 dict와 set

### 체이닝(폐쇄 주소 방식)

테이블의 각 칸이 **연결 리스트의 머리**가 된다. 충돌한 키는 같은 칸의 리스트에 붙는다. 같은 예제를 체이닝으로 넣으면 11번 칸에 63 -> 50 -> 37이 이어진다(새 키를 맨 앞에 붙이므로).

| 비교 | 개방 주소 방식 | 체이닝 |
|---|---|---|
| 저장 공간 | 테이블만 | 테이블 + 노드 |
| 적재율 한계 | 1을 넘을 수 없다. 0.5 ~ 0.7을 넘으면 급격히 느려진다 | 1을 넘어도 동작한다 |
| 삭제 | 삭제 표시가 필요하다 | 리스트에서 떼어 내면 끝 |
| 캐시 효율 | 좋다 (연속된 메모리) | 나쁘다 (노드가 흩어짐) |
| 사용 예 | 파이썬 dict, set | 자바 HashMap (체인이 길면 트리로 바꿈) |

**적재율** alpha = N / M. 체이닝의 평균 탐색 시간은 O(1 + alpha)이다. 적재율이 정해진 값을 넘으면 테이블을 두 배로 키우고 모든 키를 다시 넣는다(**재해싱**). 한 번은 O(N)이지만 드물게 일어나므로, 연산 하나의 평균 비용은 O(1)로 유지된다.

### 파이썬 dict와 set

| 연산 | list | set / dict |
|---|---|---|
| `x in data` | O(N) | 평균 O(1) |
| 추가 | `append` O(1) | `add`, `d[k] = v` 평균 O(1) |
| 삭제 | `remove(x)` O(N) | `discard(x)`, `del d[k]` 평균 O(1) |

```python
from collections import Counter, defaultdict

def two_sum(numbers, target):
    seen = {}                               # 값 -> 인덱스
    for index, value in enumerate(numbers):
        if target - value in seen:          # 평균 O(1)
            return (seen[target - value], index)
        seen[value] = index
```

파이썬 3.7부터 dict는 **넣은 순서를 유지한다**는 것이 언어 규칙으로 보장된다. 대회에서 자주 쓰는 도구는 `Counter`(개수 세기), `defaultdict`(기본값이 있는 dict), `set`의 교집합 `&`과 합집합 `|`이다.

> **[심화] 해시 충돌 공격.** 해시 함수를 알면 일부러 같은 위치로 가는 키만 골라 보내 해시 테이블을 O(N)으로 만들 수 있다. 그래서 파이썬은 문자열 해시에 실행할 때마다 바뀌는 무작위 값(시드)을 섞는다. 정수의 해시는 값 그대로라서, 대회 문제에 따라 정수 키를 일부러 충돌시키는 입력이 나오기도 한다.

### 14차시 확인 퀴즈

1. 체이닝에서 키가 1000개, 테이블 칸이 100개이면 평균 체인 길이는?
2. 리스트 `names`(10만 개)에서 다른 이름 10만 개가 각각 있는지 확인하려고 한다. 가장 먼저 할 일은?

<details>
<summary>정답과 해설</summary>

1. 적재율 alpha = 1000 / 100 = 10이므로 평균 10이다.
2. `name_set = set(names)`로 집합을 만든다. 이후 확인 한 번이 평균 O(1)이라 전체가 약 20만 번 연산으로 끝난다. 리스트에서 찾으면 최악의 경우 100억 번이 된다.

</details>

### Part 6 코딩 테스트

<!-- AUTO:CODING P6-1 P6-2 P6-3 P6-4 P6-5 P6-6 -->
#### [P6-1] 두 수의 합 (Two Sum) (난이도: 하)

서로 다른 정수 리스트 `numbers`와 정수 `target`이 주어진다. 더해서 `target`이 되는 두 원소의 인덱스 `i < j`를 `(i, j)`로 반환하라.
답은 정확히 하나만 존재한다. (길이 <= 100,000이므로 모든 쌍을 확인하는 O(N^2) 방법으로는 시간이 부족하다)

| 입력 | 출력 |
|---|---|
| `[2, 7, 11, 15], 9` | `(0, 1)` |
| `[3, 2, 4], 6` | `(1, 2)` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part06_hash_practice.ipynb)에서 `P6-1` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
def two_sum(numbers, target):
    seen = {}                          # 지금까지 본 값 -> 인덱스
    for index, value in enumerate(numbers):
        need = target - value          # 짝이 되어야 할 값
        if need in seen:               # 평균 O(1) 탐색
            return (seen[need], index)
        seen[value] = index
    return None
```

각 원소에 대해 '짝이 되는 값'이 이미 나왔는지를 딕셔너리로 확인한다. 한 번만 훑으면 되므로 평균 O(N)이다.
정렬 후 두 포인터로도 풀 수 있지만 원래 인덱스를 따로 기억해야 한다. 코딩 테스트 1번 문제로 가장 자주 나오는 유형이다.

</details>

#### [P6-2] 듣도 보도 못한 사람 (난이도: 하)

관련 문제: 백준 1764 듣보잡

듣도 못한 사람의 명단 `heard`와 보도 못한 사람의 명단 `seen`이 주어진다(각 명단 안에는 중복이 없다).
두 명단에 모두 있는 이름을 사전순으로 정렬한 리스트로 반환하라. (각 명단 <= 100,000명)

| 입력 | 출력 |
|---|---|
| `['ohhenrie', 'charlie', 'baesangwook'], ['obama', 'baesangwook', 'ohhenrie', 'clinton']` | `['baesangwook', 'ohhenrie']` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part06_hash_practice.ipynb)에서 `P6-2` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
def common_names(heard, seen):
    heard_set = set(heard)
    return sorted(name for name in seen if name in heard_set)
```

한쪽을 집합으로 만들면 다른 쪽의 각 이름을 평균 O(1)에 확인할 수 있다. `sorted(set(heard) & set(seen))`처럼 교집합 연산자를 써도 된다.
`name in heard`처럼 리스트에서 찾으면 최악의 경우 100억 번 비교가 필요하다.

</details>

#### [P6-3] 선형 조사 해시 테이블 만들기 (난이도: 중)

크기가 `size`인 해시 테이블(처음에는 모든 칸이 `None`)에 서로 다른 정수 `keys`를 차례로 넣는다.
해시 함수는 `key % size`이고 충돌하면 **선형 조사**로 다음 칸(끝 다음은 0번)을 본다.
키의 개수는 `size` 이하이다. 모두 넣은 뒤의 테이블(리스트)을 반환하라.

| 입력 | 출력 |
|---|---|
| `[25, 37, 18, 55, 22, 35, 50, 63], 13` | `[50, 63, None, 55, None, 18, None, None, None, 22, 35, 37, 25]` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part06_hash_practice.ipynb)에서 `P6-3` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
def linear_probe_table(keys, size):
    table = [None] * size
    for key in keys:
        slot = key % size                 # 초기 위치
        while table[slot] is not None:    # 빈칸이 나올 때까지
            slot = (slot + 1) % size      # 다음 칸 (원형으로)
        table[slot] = key
    return table
```

교재 프로그램 6-1의 핵심만 남긴 것이다. 끝에 닿으면 0번으로 돌아가도록 `% size`를 붙이는 것을 잊지 말자.
키 수가 size 이하이므로 빈칸은 반드시 존재하고, 무한 루프는 생기지 않는다.

</details>

#### [P6-4] 체이닝 버킷 분석 (난이도: 중)

크기 `size`인 체이닝 해시 테이블에 서로 다른 정수 `keys`를 차례로 넣는다(해시 함수 `key % size`, 새 키는 체인의 **맨 앞**에 넣는다).
각 칸에 저장된 키들을 체인의 앞에서부터 나열한 리스트들의 리스트를 반환하라.

| 입력 | 출력 |
|---|---|
| `[25, 37, 18, 55, 22, 35, 50, 63], 13` | `[[], [], [], [55], [], [18], [], [], [], [35, 22], [], [63, 50, 37], [25]]` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part06_hash_practice.ipynb)에서 `P6-4` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
def chain_buckets(keys, size):
    buckets = [[] for _ in range(size)]
    for key in keys:
        buckets[key % size].insert(0, key)    # 체인의 맨 앞에 삽입
    return buckets
```

교재 프로그램 6-6처럼 새 노드는 체인의 맨 앞에 붙인다(연결 리스트의 맨 앞 삽입은 O(1)).
파이썬 리스트로 흉내 낼 때 `insert(0, key)`는 O(체인 길이)이지만, 체인이 짧으므로 문제가 없다.
`[[]] * size`로 만들면 모든 칸이 같은 리스트를 가리키는 버그가 생긴다. 리스트 컴프리헨션으로 만들어야 한다.

</details>

#### [P6-5] 가장 긴 연속된 수 (난이도: 상)

정렬되지 않은 정수 리스트 `values`가 주어진다. 값이 1씩 연속으로 이어지는 수들(예: 4, 5, 6, 7)의 최대 개수를 반환하라.
순서는 상관없고 중복은 하나로 센다. 빈 리스트이면 0이다. **정렬 없이 평균 O(N)**에 해결해 보자.

| 입력 | 출력 |
|---|---|
| `[100, 4, 200, 1, 3, 2]` | `4` |
| `[0, 3, 7, 2, 5, 8, 4, 6, 0, 1]` | `9` |
| `[]` | `0` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part06_hash_practice.ipynb)에서 `P6-5` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

모든 수에서 위로 세어 올라가면 O(N^2)가 될 수 있다. '구간의 시작'(value-1이 없는 수)에서만 세면 각 수는 많아야 두 번 확인되므로 평균 O(N)이다.
집합의 평균 O(1) 탐색을 이용하는 대표적인 문제이다. 정렬로 풀면 O(N log N)이다.

</details>

#### [P6-6] 합이 K인 구간의 수 (난이도: 상)

정수 리스트 `values`(음수 포함)와 정수 `target`이 주어진다. 연속된 구간(길이 1 이상) 중 원소의 합이 `target`인 구간의 개수를 반환하라.
(길이 <= 100,000)

| 입력 | 출력 |
|---|---|
| `[1, 1, 1], 2` | `2` |
| `[1, 2, 3], 3` | `2` |
| `[1, -1, 0], 0` | `3` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part06_hash_practice.ipynb)에서 `P6-6` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

구간 (i, j]의 합은 prefix[j] - prefix[i]이다. 이 값이 target이려면 prefix[i] = prefix[j] - target이어야 한다.
지금까지 나온 누적 합의 개수를 딕셔너리에 저장해 두면, 구간의 끝마다 O(1)로 답을 더할 수 있다. 전체 O(N)이다.
음수가 있으므로 두 포인터 기법은 쓸 수 없다. `prefix_count[0] = 1` 초기화를 빠뜨리는 실수가 가장 흔하다.

</details>
<!-- /AUTO -->

---

## 대회에서는 이렇게 나온다

| 유형 | 핵심 | 대표 문제 (백준) |
|---|---|---|
| 존재 확인 | set | 1920 수 찾기, 10815 숫자 카드 |
| 교집합 | set & set | 1764 듣보잡 |
| 개수 세기 | Counter, dict | 10816 숫자 카드 2 |
| 이름 <-> 번호 | dict 두 개 | 1620 나는야 포켓몬 마스터 이다솜 |
| 누적 합 + 해시 | prefix 값의 개수 저장 | 구간 합이 K인 부분 배열 개수 (코딩 테스트 단골) |
| 문자열 해싱 | 다항식 해시, 라빈-카프 | 부분 문자열 비교 문제 |

**흔한 실수**

- `x in list`를 반복문 안에서 써서 O(N^2)이 된다.
- `[[]] * size`로 버킷을 만들어 모든 칸이 같은 리스트를 공유한다. `[[] for _ in range(size)]`로 만들어야 한다.
- 리스트는 해시할 수 없어 dict의 키나 set의 원소로 쓸 수 없다. 튜플로 바꾸어 쓴다.

---

## 이야기: 양동이에 나누어 담으라는 메모

![룬의 양동이](../assets/illustrations/part06_luhn.png)

1953년 1월, IBM의 연구원 한스 페터 룬(Hans Peter Luhn)은 사내 메모 한 장을 썼다. 정보를 번호에 따라 여러 개의 **양동이(bucket)** 에 나누어 담아 두면 찾을 때 그 양동이만 뒤지면 된다는 아이디어였다. 커누스는 이 메모가 해싱, 그리고 충돌한 항목을 사슬처럼 잇는 체이닝의 시작이라고 기록했다. 거의 같은 시기에 진 암달(Gene Amdahl) 등 IBM의 다른 연구원들도 IBM 701 어셈블러를 만들면서 해싱을 독립적으로 고안했다. 선형 조사는 암달의 아이디어로 알려져 있다.

룬은 독학으로 공부한 발명가였다. 지금도 신용카드 번호의 마지막 자리를 검사하는 데 쓰이는 '룬 알고리즘'과, 문서에서 핵심 단어를 뽑아 색인을 만드는 KWIC 색인도 그의 작품이다.

**AI와 연결하기.** 해싱은 AI에서도 중요한 도구이다.

- **지역 민감 해싱(LSH)**: 비슷한 데이터가 같은 양동이에 들어가도록 일부러 설계한 해시이다(Indyk와 Motwani, 1998). 수많은 이미지나 문서에서 비슷한 것을 빠르게 찾을 때 쓴다.
- **해싱 트릭**: 단어처럼 종류가 끝없이 많은 특징을 해시 함수로 정해진 크기의 벡터에 담는 기법이다(Weinberger 외, 2009).
- 2023년 딥마인드의 AlphaDev는 정렬뿐 아니라 짧은 입력용 **해시 함수**도 더 빠르게 다듬어, 그 결과가 구글의 오픈소스 C++ 라이브러리 Abseil에 반영되었다.

---

## 정리

- 해시 테이블은 해시 함수로 위치를 바로 계산해 평균 O(1)에 연산한다. 최악의 경우는 O(N)이다.
- 충돌 해결: 개방 주소 방식(선형, 이차, 랜덤, 이중 해싱)과 체이닝. 개방 주소 방식의 삭제에는 삭제 표시가 필요하다.
- 적재율이 커지면 느려지므로 테이블을 키우고 다시 넣는다.
- 대회에서는 dict, set, Counter를 적극적으로 쓴다.

**참고 자료**: D. E. Knuth, The Art of Computer Programming Vol. 3, 6.4절 History. / H. Stevens, "Hans Peter Luhn and the Birth of the Hashing Algorithm", IEEE Spectrum, 2018. / P. Indyk, R. Motwani, "Approximate Nearest Neighbors: Towards Removing the Curse of Dimensionality", STOC 1998.
