# 08. Part 7 정렬

**학습 목표**

- 선택, 삽입, 쉘, 힙, 합병, 퀵, 기수 정렬의 동작 원리를 단계별로 설명할 수 있다.
- 각 정렬의 최선/평균/최악 시간 복잡도, 추가 메모리, 안정성을 비교할 수 있다.
- 분할 정복(합병 정렬, 퀵 정렬)의 구조를 순환으로 구현할 수 있다.
- 파이썬 내장 정렬과 key 매개변수를 문제 해결에 활용할 수 있다.

## 이 단원의 자료

<!-- AUTO:LINKS part07 -->
| 학습 자료 | 바로 가기 |
|---|---|
| 실습 노트북 (자동 채점) | [Colab 에서 열기](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part07_sort_practice.ipynb) / [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/notebooks/part07_sort_practice.ipynb) |
| 단계별 시각화 | [sorting.html](https://nabilera1.github.io/DSA-in-Python/visualizer/sorting.html) |
| 학생 활동지 | [활동지](08-1-part07-worksheet.md) |
| 예상 시험 문제 | [난이도별 문제](08-2-part07-exam.md) |
| 이 단원 소스코드 전체 (zip) | [part07_sort_code.zip](https://github.com/nabilera1/DSA-in-Python/blob/main/downloads/part07_sort_code.zip) |

**이 단원의 소스코드**

| 파일 | 내용 | 보기 | 내려받기 |
|---|---|---|---|
| `heap_sort.py` | [프로그램 7-4] 힙 정렬 (Heap Sort, 1964, J. W. J. Williams) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part07_sort/heap_sort.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part07_sort/heap_sort.py) |
| `heapq_sort.py` | [프로그램 7-5] 파이썬 heapq 모듈을 이용한 정렬 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part07_sort/heapq_sort.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part07_sort/heapq_sort.py) |
| `insertion_sort.py` | [프로그램 7-2] 삽입 정렬 (Insertion Sort) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part07_sort/insertion_sort.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part07_sort/insertion_sort.py) |
| `lsd_radix_sort.py` | [프로그램 7-8] LSD 기수 정렬 (Least Significant Digit Radix Sort) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part07_sort/lsd_radix_sort.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part07_sort/lsd_radix_sort.py) |
| `merge_sort.py` | [프로그램 7-6] 합병 정렬 (Merge Sort, 1945, John von Neumann) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part07_sort/merge_sort.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part07_sort/merge_sort.py) |
| `quick_sort.py` | [프로그램 7-7] 퀵 정렬 (Quick Sort, 1959, Tony Hoare) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part07_sort/quick_sort.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part07_sort/quick_sort.py) |
| `selection_sort.py` | [프로그램 7-1] 선택 정렬 (Selection Sort) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part07_sort/selection_sort.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part07_sort/selection_sort.py) |
| `shell_sort.py` | [프로그램 7-3] 쉘 정렬 (Shell Sort, 1959, Donald Shell) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part07_sort/shell_sort.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part07_sort/shell_sort.py) |
| `sort_benchmark.py` | [보충 학습] 정렬 알고리즘 실행 시간 비교 실험 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part07_sort/sort_benchmark.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part07_sort/sort_benchmark.py) |

> 내려받기: "원본 파일"을 연 뒤 다른 이름으로 저장하거나, zip 파일을 받는다. 모든 코드는 `python 파일명.py`로 바로 실행된다.
<!-- /AUTO -->

---

## 15차시. 선택, 삽입, 쉘 정렬

모든 정렬은 [정렬 시각화](https://nabilera1.github.io/DSA-in-Python/visualizer/sorting.html)에서 교재의 데이터(54, 88, 77, 26, ...)로 한 단계씩 확인할 수 있다. 화면 오른쪽의 비교 횟수와 교환 횟수를 꼭 함께 보자.

### 선택 정렬

정렬되지 않은 부분에서 최솟값을 **선택**해 그 부분의 맨 앞과 교환한다.

- 비교 횟수는 입력과 상관없이 항상 N(N-1)/2번이다. 최선, 평균, 최악 모두 O(N^2)이다.
- 교환은 많아야 N-1번이다. 교환 비용이 큰 데이터에 유리하다.
- **불안정** 정렬이다. 예: [5a, 5b, 2]는 [2, 5b, 5a]가 된다.

### 삽입 정렬

왼쪽은 정렬되어 있다고 보고, 새 원소를 왼쪽으로 옮기며 알맞은 자리에 **삽입**한다. 손에 든 카드를 정리하는 방법과 같다.

```python
def insertion_sort(values):
    for current in range(1, len(values)):
        position = current
        while position > 0 and values[position - 1] > values[position]:
            values[position - 1], values[position] = values[position], values[position - 1]
            position -= 1          # 왼쪽 원소가 더 크지 않으면 멈춘다
    return values
```

- 최선(이미 정렬됨) O(N), 평균과 최악 O(N^2). 안정 정렬이다.
- 거의 정렬된 데이터와 작은 데이터에 매우 빠르다.

> **원본 코드 수정 사항 (중요).** 원본 프로그램 7-2는 안쪽 반복을 `for j in range(i, 0, -1)`로 끝까지 돈다. 교환할 필요가 없어도 멈추지 않으므로, 이미 정렬된 입력에서도 비교를 N(N-1)/2번 한다. 결과는 맞지만 "삽입 정렬의 최선 경우는 O(N)"이라는 이론과 맞지 않는다. 시각화에서 "정렬된 입력"을 눌러 두 버전의 비교 횟수를 따져 보자(수정한 버전은 N-1번이다). 코딩 테스트 P7-1의 채점 데이터에는 이 차이를 가려내는 테스트가 들어 있다.

### 쉘 정렬

삽입 정렬은 원소를 한 칸씩만 옮겨서 느리다. 1959년 도널드 셸(Donald Shell)은 **간격(gap)만큼 떨어진 원소끼리** 먼저 삽입 정렬을 하고, 간격을 줄여 가는 방법을 제안했다. 마지막 간격 1에서는 거의 정렬된 상태라 빠르게 끝난다.

- 간격 수열에 따라 성능이 달라진다. 3h+1 수열(1, 4, 13, 40, ...)이면 최악 O(N^1.5)이다.
- 평균 시간 복잡도는 아직 정확히 밝혀지지 않은 문제이다.

### 15차시 확인 퀴즈

1. [3, 1, 2]를 선택 정렬할 때 첫 번째 단계가 끝난 결과는?
2. 다음 중 이미 정렬된 리스트를 받았을 때 가장 빨리 끝나는 것은? 선택 정렬 / (수정한) 삽입 정렬

<details>
<summary>정답과 해설</summary>

1. [1, 3, 2]. 전체에서 최솟값 1을 찾아 0번 자리의 3과 교환한다.
2. 삽입 정렬. 각 원소가 왼쪽 원소와 한 번 비교하고 멈추므로 O(N)이다. 선택 정렬은 정렬 여부와 상관없이 O(N^2)이다.

</details>

---

## 16차시. 힙, 합병, 퀵 정렬

### 힙 정렬 (1964, J. W. J. Williams)

1. 리스트를 최대 힙으로 만든다. O(N)
2. 루트(최댓값)를 맨 뒤 원소와 교환하고, 힙 크기를 1 줄인 뒤 루트에서 downheap한다. 이것을 N-1번 반복한다. O(N log N)

최악의 경우에도 O(N log N)이고 추가 메모리가 거의 없다. 불안정 정렬이다.

### 합병 정렬 (1945, 존 폰 노이만)

**분할 정복**의 대표 예이다.

1. **분할**: 리스트를 반으로 나눈다.
2. **정복**: 각 절반을 순환으로 정렬한다.
3. **합병**: 정렬된 두 절반의 맨 앞끼리 비교하며 작은 것부터 꺼내 하나로 합친다.

- 분할이 항상 반반이므로 높이 log N인 트리가 생기고, 각 층의 합병에 O(N)이 든다. 최선, 평균, 최악 모두 O(N log N)이다.
- 같은 값이면 왼쪽 것을 먼저 꺼내므로(`<=`) **안정** 정렬이다.
- 보조 리스트가 필요하다(추가 메모리 O(N)).
- 합병하면서 **역순쌍**의 개수를 셀 수 있다(코딩 테스트 P7-5).

### 퀵 정렬 (1959, 토니 호어)

1. 피벗을 하나 고른다(교재: 맨 앞 원소).
2. **분할**: 피벗보다 작은 것은 왼쪽, 큰 것은 오른쪽으로 모은다. 피벗은 최종 위치에 놓인다.
3. 왼쪽과 오른쪽 부분을 각각 순환으로 정렬한다.

```python
def partition(values, pivot, high):
    left, right = pivot + 1, high
    while True:
        while left < high and values[left] < values[pivot]:
            left += 1
        while right > pivot and values[right] > values[pivot]:
            right -= 1
        if right <= left:
            break
        values[left], values[right] = values[right], values[left]
        left += 1
        right -= 1
    values[pivot], values[right] = values[right], values[pivot]
    return right
```

- 평균 O(N log N)이고 실제로 매우 빠르다. 하지만 **최악 O(N^2)** 이다. 맨 앞 원소를 피벗으로 쓰면 이미 정렬된 입력이 바로 최악이다(시각화에서 "정렬된 입력"으로 확인).
- 최악을 피하는 방법: 무작위 피벗, 세 값의 중앙값 피벗. 같은 값이 많으면 3-way 분할을 쓴다(연습문제 7-43).
- 불안정 정렬이다.

### 16차시 확인 퀴즈

1. 합병 정렬로 원소 8개를 정렬할 때 분할 트리의 높이(층 수, 원소 1개짜리 층 포함)는?
2. 퀵 정렬의 분할이 끝났을 때 반드시 성립하는 사실은?

<details>
<summary>정답과 해설</summary>

1. 4층이다(8 -> 4 -> 2 -> 1). log2 8 = 3번 나누므로 층은 3 + 1 = 4개이다.
2. 피벗이 정렬 후의 최종 위치에 놓이고, 피벗 왼쪽은 모두 피벗 이하, 오른쪽은 모두 피벗 이상이다.

</details>

---

## 17차시. 기수 정렬, 정렬 비교, 파이썬의 정렬

### LSD 기수 정렬

비교를 하지 않는 정렬이다. **가장 덜 중요한 자리(오른쪽)부터** 한 자리씩 안정적으로 정렬한다. 교재 예제는 공항 코드 16개를 세 번째 글자, 두 번째 글자, 첫 번째 글자 순으로 정렬한다.

- 각 자리는 **계수 정렬**로 정렬한다: 빈도 세기 -> 누적 합으로 시작 위치 구하기 -> 앞에서부터 제자리에 복사.
- 시간 O(W(N + R)) (W: 자릿수, R: 문자 종류 수).
- 각 단계가 **안정적**이어야 앞 단계에서 정한 순서가 보존된다. 이것이 기수 정렬이 동작하는 핵심 이유이다.

### 정렬 알고리즘 비교

| 정렬 | 최선 | 평균 | 최악 | 추가 메모리 | 안정성 |
|---|---|---|---|---|---|
| 선택 | N^2 | N^2 | N^2 | 1 | 불안정 |
| 삽입 | N | N^2 | N^2 | 1 | 안정 |
| 쉘 (3h+1) | N log N | 열린 문제 | N^1.5 | 1 | 불안정 |
| 힙 | N log N | N log N | N log N | 1 | 불안정 |
| 합병 | N log N | N log N | N log N | N | 안정 |
| 퀵 | N log N | N log N | N^2 | log N | 불안정 |
| LSD 기수 | WN | WN | WN | N + R | 안정 |

**비교 정렬의 한계.** 원소를 비교만 해서 정렬하는 알고리즘은 최악의 경우 적어도 log2(N!) 번, 즉 Omega(N log N) 번 비교해야 한다. N!가지 순서를 구별해야 하기 때문이다. 기수 정렬은 비교를 하지 않으므로 이 한계를 받지 않는다.

### 파이썬의 정렬

파이썬의 `sorted()`와 `list.sort()`는 팀 피터스(Tim Peters)가 2002년에 만든 **Timsort**에서 출발했다. 데이터에 이미 정렬된 구간(run)이 있으면 그것을 찾아 이용하고, 짧은 구간은 삽입 정렬로, 긴 구간은 합병으로 처리한다. **파이썬 3.11부터는** 구간을 합치는 순서(합병 정책)를 먼로(Ian Munro)와 와일드(Sebastian Wild)의 **Powersort** 방식으로 바꾸었다. 안정 정렬이고 최악의 경우 O(N log N)이다.

```python
students = [('kim', 3, 88), ('lee', 1, 92), ('park', 3, 75)]
students.sort(key=lambda student: (-student[2], student[0]))   # 점수 내림차순, 같으면 이름순
```

대회에서는 직접 만든 정렬보다 내장 정렬이 수십 배 빠르다. **key를 잘 설계하는 것**이 중요하다. 여러 기준은 튜플로, 내림차순은 부호를 바꾸거나 `reverse=True`로 처리한다. 비교 함수가 꼭 필요하면 `functools.cmp_to_key`를 쓴다(P7-6).

### Part 7 코딩 테스트

<!-- AUTO:CODING P7-1 P7-2 P7-3 P7-4 P7-5 P7-6 -->
#### [P7-1] 삽입 정렬 직접 구현 (난이도: 하)

정수 리스트 `values`를 **삽입 정렬**로 오름차순 정렬하여 반환하라. `sorted()`, `sort()`는 쓰지 않는다.
채점 테스트에는 이미 정렬된 원소 6,000개가 들어 있다. 삽입 정렬의 최선 경우가 O(N)이 되도록 구현했는지 확인해 보자.

| 입력 | 출력 |
|---|---|
| `[5, 2, 4, 6, 1, 3]` | `[1, 2, 3, 4, 5, 6]` |
| `[]` | `[]` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part07_sort_practice.ipynb)에서 `P7-1` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
def insertion_sort(values):
    for current in range(1, len(values)):
        item = values[current]
        position = current
        while position > 0 and values[position - 1] > item:   # 더 큰 값을 오른쪽으로 민다
            values[position] = values[position - 1]
            position -= 1
        values[position] = item                               # 빈자리에 삽입
    return values
```

`while` 조건에 `values[position - 1] > item`을 함께 두었기 때문에 이미 정렬된 입력에서는 비교 한 번 만에 멈춘다.
그래서 최선의 경우가 O(N)이 된다. 원본 프로그램 7-2처럼 `for`로 끝까지 비교하면 결과는 같아도 항상 O(N^2)이다.
`>`를 `>=`로 바꾸면 같은 값의 순서가 바뀌어 안정성을 잃는다.

</details>

#### [P7-2] 나이순 정렬 (안정 정렬) (난이도: 하)

관련 문제: 백준 10814 나이순 정렬

회원 정보가 `[나이, 이름]` 리스트로 가입한 순서대로 주어진다. 나이가 적은 순으로 정렬하고,
나이가 같으면 **먼저 가입한 사람이 앞에** 오도록 정렬한 리스트를 반환하라.

| 입력 | 출력 |
|---|---|
| `[[21, 'Junkyu'], [21, 'Dohyun'], [20, 'Sunyoung']]` | `[[20, 'Sunyoung'], [21, 'Junkyu'], [21, 'Dohyun']]` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part07_sort_practice.ipynb)에서 `P7-2` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
def sort_members(members):
    return sorted(members, key=lambda member: member[0])   # 파이썬 sorted 는 안정 정렬
```

`sorted`는 안정 정렬이므로 나이(key)가 같으면 원래 순서, 즉 가입 순서가 그대로 유지된다.
`sorted(members)`처럼 key 없이 정렬하면 나이가 같을 때 이름순으로 정렬되어 틀린다.
안정성이 '여러 기준 정렬'에서 왜 중요한지 보여 주는 문제이다.

</details>

#### [P7-3] 합병 정렬 직접 구현 (난이도: 중)

정수 리스트 `values`를 **합병 정렬**로 오름차순 정렬한 새 리스트를 반환하라. (`sorted()`, `sort()` 사용 금지, 길이 <= 100,000)

| 입력 | 출력 |
|---|---|
| `[38, 27, 43, 3, 9, 82, 10]` | `[3, 9, 10, 27, 38, 43, 82]` |
| `[1]` | `[1]` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part07_sort_practice.ipynb)에서 `P7-3` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

순환 깊이는 log2(100,000), 약 17이므로 재귀 한도 걱정이 없다. 슬라이싱 때문에 추가 메모리가 들지만 시간은 O(N log N)이다.
교재 프로그램 7-6처럼 보조 리스트 하나를 재사용하면 메모리 할당을 줄일 수 있다.

</details>

#### [P7-4] K번째로 작은 수 (퀵 선택) (난이도: 중)

관련 문제: 백준 11004 K번째 수

정수 리스트 `values`에서 `k`번째로 작은 수(1번째가 최솟값)를 반환하라. 정렬하지 않고
**퀵 정렬의 분할(partition)**을 이용해 평균 O(N)에 구해 보자. (길이 <= 200,000, 이미 정렬된 입력도 있다)

| 입력 | 출력 |
|---|---|
| `[4, 1, 2, 3, 5], 2` | `2` |
| `[7, 7, 7], 3` | `7` |
| `[-1], 1` | `-1` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part07_sort_practice.ipynb)에서 `P7-4` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

분할한 뒤 k가 속한 쪽만 계속 보므로 평균 비교 횟수는 N + N/2 + N/4 + ... = 2N, 즉 O(N)이다(퀵 선택, Hoare 1961).
맨 앞 원소를 피벗으로 쓰면 정렬된 입력에서 O(N^2)이 된다. 무작위 피벗을 쓰거나 '같은 값' 그룹을 따로 세는 것이 중요하다.
실전에서는 `sorted(values)[k-1]`(O(N log N))도 충분히 빠르다. 두 방법의 시간을 직접 비교해 보자.

</details>

#### [P7-5] 역순쌍의 개수 (난이도: 상)

관련 문제: 백준 1517 버블 소트

리스트 `values`에서 `i < j`이면서 `values[i] > values[j]`인 쌍 (i, j)의 개수를 반환하라.
이 값은 버블 정렬을 할 때 일어나는 교환 횟수와 같다. (길이 <= 100,000이므로 모든 쌍을 세는 방법으로는 시간이 부족하다)

| 입력 | 출력 |
|---|---|
| `[3, 2, 1]` | `3` |
| `[1, 2, 3]` | `0` |
| `[2, 4, 1, 3, 5]` | `3` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part07_sort_practice.ipynb)에서 `P7-5` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

합병할 때 오른쪽 원소가 먼저 나가면, 아직 남아 있는 왼쪽 원소들은 모두 그 원소보다 크고 위치는 앞에 있다.
즉 그만큼의 역순쌍이 생긴다. 합병 정렬과 같은 O(N log N)이다. 같은 값은 역순쌍이 아니므로 `<=`를 써야 한다.
답은 최대 약 50억이지만 파이썬 정수는 넘치지 않는다. C++/Java에서는 64비트 정수를 써야 한다.

</details>

#### [P7-6] 가장 큰 수 만들기 (난이도: 상)

0 이상의 정수 리스트 `numbers`의 수들을 모두 이어 붙여 만들 수 있는 가장 큰 수를 **문자열**로 반환하라.
예를 들어 [3, 30, 34, 5, 9]이면 "9534330"이다. 모든 수가 0이면 "0"을 반환한다.

| 입력 | 출력 |
|---|---|
| `[6, 10, 2]` | `'6210'` |
| `[3, 30, 34, 5, 9]` | `'9534330'` |
| `[0, 0]` | `'0'` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part07_sort_practice.ipynb)에서 `P7-6` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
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
```

'3'과 '30'은 사전순으로는 '30'이 크지만 이어 붙이면 '330' > '303'이므로 '3'이 앞에 와야 한다.
두 문자열 a, b를 a+b와 b+a로 비교하는 기준은 추이성이 성립하므로 정렬 기준으로 쓸 수 있다.
`cmp_to_key`로 비교 함수를 key로 바꾼다. 모든 수가 0일 때 "000"이 아니라 "0"을 반환해야 한다.

</details>
<!-- /AUTO -->

---

## 대회에서는 이렇게 나온다

| 유형 | 핵심 | 대표 문제 (백준) |
|---|---|---|
| 내장 정렬 | sorted, sys.stdin 빠른 입력 | 2750, 2751 수 정렬하기 |
| 계수 정렬 | 값의 범위가 작을 때, 메모리 제한 | 10989 수 정렬하기 3 |
| 여러 기준 정렬 | key=튜플 | 11650 좌표 정렬하기, 1181 단어 정렬 |
| 안정 정렬 | key 하나만 지정 | 10814 나이순 정렬 |
| 합병 정렬 응용 | 역순쌍 | 1517 버블 소트 |
| 선택 알고리즘 | K번째 수 | 11004 K번째 수 |
| 비교 함수 | cmp_to_key | 가장 큰 수 만들기 |

**흔한 실수**

- 10989처럼 메모리 제한이 작은 문제에서 1000만 개를 리스트에 모두 담는다. 값의 범위가 작으면 개수 배열(계수 정렬)을 쓴다.
- 직접 구현한 퀵 정렬로 이미 정렬된 큰 입력을 받아 O(N^2)과 재귀 한도 초과를 함께 겪는다.

---

## 이야기: 모스크바의 사전과 퀵 정렬

![퀵 정렬의 분할](../assets/illustrations/part07_quicksort.png)

1959년, 영국의 젊은 대학원생 토니 호어(Tony Hoare)는 모스크바 국립대학에서 콜모고로프의 지도 아래 기계 번역을 공부하고 있었다. 러시아어 문장을 영어로 옮기려면 단어를 사전에서 찾아야 하는데, 당시 사전은 자기 테이프에 알파벳순으로 저장되어 있었다. 테이프는 앞에서부터 차례로만 읽을 수 있으므로 문장의 단어들을 먼저 알파벳순으로 정렬해 두어야 했다. 호어가 처음 떠올린 방법은 문장 길이의 제곱에 비례하는 시간이 걸렸다. 두 번째로 떠올린 방법이 퀵 정렬이다.

그는 영국으로 돌아온 뒤 1961년 ALGOL 60 강좌에서 순환을 배우고 나서야 퀵 정렬을 깔끔하게 프로그램으로 쓸 수 있었다. 퀵 정렬은 1961년과 1962년에 발표되었다. 호어는 이후 프로그램이 올바른지 수학적으로 증명하는 '호어 논리'를 만들었고, 프로그래밍 언어의 정의와 설계에 기여한 공로로 1980년 튜링상을 받았다. 그는 **2026년 3월 5일 92세로 세상을 떠났다.** 영국 언론의 부고 제목은 "퀵 정렬의 발명가, 기저 사례에 도달하다"였다.

합병 정렬은 그보다 앞선 1945년, 존 폰 노이만이 초기 컴퓨터 EDVAC을 위해 고안했다. 쉘 정렬은 1959년, 힙 정렬은 1964년에 발표되었다. 오늘날 우리가 배우는 정렬 알고리즘 대부분이 컴퓨터가 처음 만들어지던 20년 사이에 탄생했다.

**AI와 연결하기.** 2023년 6월, 구글 딥마인드는 『네이처』에 AlphaDev를 발표했다. 바둑을 둔 알파제로처럼 강화학습으로 '더 빠른 정렬 코드 찾기 게임'을 하게 했더니, 원소 3개, 4개, 5개를 정렬하는 어셈블리 코드를 사람이 수십 년 다듬은 것보다 짧게 찾아냈다. 이 코드는 LLVM의 C++ 표준 라이브러리 정렬 함수에 실제로 들어갔다. 강화학습이 찾은 알고리즘이 이 라이브러리에 들어간 첫 사례이다. 같은 해 파이썬 3.11에 들어간 Powersort는 사람이 이론으로 찾은 개선이다. 정렬은 70년이 지난 지금도 연구되고 있다.

---

## 정리

- O(N^2) 정렬(선택, 삽입)은 단순하다. 삽입 정렬은 거의 정렬된 데이터에 강하다.
- O(N log N) 정렬: 힙(제자리, 불안정), 합병(안정, 추가 메모리), 퀵(평균 가장 빠름, 최악 N^2).
- 비교 정렬의 하한은 Omega(N log N)이다. 기수 정렬은 비교 없이 O(WN)이다.
- 실전에서는 내장 정렬과 key를 쓴다. 파이썬 정렬은 안정 정렬이다.

**참고 자료**: C. A. R. Hoare, "Quicksort", The Computer Journal, 1962. / J. I. Munro, S. Wild, "Nearly-Optimal Mergesorts: Fast, Practical Sorting Methods That Optimally Adapt to Existing Runs", ESA 2018. / D. J. Mankowitz 외, "Faster sorting algorithms discovered using deep reinforcement learning", Nature 618, 2023.
