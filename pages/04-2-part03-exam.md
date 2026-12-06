# 04-2. Part 3 예상 시험 문제

## 난이도 하

**1.** 스택의 특성을 나타내는 말은? ① FIFO ② LIFO ③ 우선순위 ④ 임의 접근

**2.** 파이썬 리스트로 스택을 구현할 때 top으로 쓰기에 알맞은 곳은 리스트의 앞(0번)과 끝(-1번) 중 어디인가? 이유도 쓰시오.

**3.** 스택이 쓰이는 예가 **아닌** 것은? ① 함수 호출 관리 ② 괄호 검사 ③ 프린터 인쇄 대기열 ④ 되돌리기(Undo)

**4.** 빈 큐에 A, B, C를 넣고 두 번 꺼낸 뒤 D를 넣었다. 큐의 front에 있는 값은?

<details>
<summary>난이도 하 정답과 해설</summary>

1. ②
2. 끝(-1번). `append`와 `pop()`이 O(1)이다. 앞을 쓰면 `insert(0, x)`와 `pop(0)`이 O(N)이다.
3. ③ 인쇄 대기열은 먼저 온 작업을 먼저 처리하는 큐이다.
4. C

</details>

## 난이도 중

**5.** 후위 표기식 `8 2 / 3 4 * +`의 값을 구하시오.

**6.** 중위 표기식 `A * B + C * D`를 후위 표기식으로 바꾸시오.

**7.** 1부터 4까지의 수를 차례로 push할 수 있고 중간에 언제든 pop할 수 있다. pop한 순서로 만들 수 **없는** 수열은?
① 1 2 3 4  ② 4 3 2 1  ③ 3 1 2 4  ④ 2 1 4 3

**8.** 다음 함수의 결과가 `False`가 되는 입력을 고르시오.

```python
def is_balanced(text):
    stack = []
    for char in text:
        if char == '(':
            stack.append(char)
        elif char == ')':
            if not stack:
                return False
            stack.pop()
    return not stack
```
① `(())()`  ② `()()()`  ③ `(()))(`  ④ `((()))`

<details>
<summary>난이도 중 정답과 해설</summary>

5. 16. 8 / 2 = 4, 3 * 4 = 12, 4 + 12 = 16
6. `A B * C D * +`
7. ③ 3을 pop하려면 1, 2, 3을 push해야 하고, 3을 꺼낸 뒤 top은 2이므로 1을 먼저 꺼낼 수 없다.
8. ③ 다섯 번째 문자 `)`에서 스택이 비어 있어 False를 반환한다.

</details>

## 난이도 상

**9.** 리스트 `heights`의 각 원소에 대해, 그 원소보다 오른쪽에 있으면서 더 큰 첫 번째 원소의 값을 구하는(없으면 -1) O(N) 알고리즘을 작성하고, O(N)인 이유를 설명하시오.

**10.** 스택 두 개로 큐를 구현하려고 한다. `add`와 `remove`의 구현 방법을 설명하고, remove의 **분할 상환(평균)** 시간이 O(1)인 이유를 쓰시오.

**11. (서술형)** 재귀 함수 호출이 너무 깊어지면 '스택 오버플로'가 생기는 이유를 콜 스택의 동작으로 설명하시오. 파이썬에서 이 문제를 피하는 방법 두 가지도 쓰시오.

<details>
<summary>난이도 상 정답과 해설</summary>

9.
```python
def next_greater(heights):
    answer = [-1] * len(heights)
    waiting = []
    for index, value in enumerate(heights):
        while waiting and heights[waiting[-1]] < value:
            answer[waiting.pop()] = value
        waiting.append(index)
    return answer
```
각 인덱스는 스택에 한 번 push되고 많아야 한 번 pop된다. 안쪽 while 문이 실행되는 총 횟수가 N을 넘지 않으므로 전체 O(N)이다.

채점 기준(6점): 스택에 인덱스 저장 2점, pop 조건과 답 기록 2점, 시간 복잡도 근거 2점

10. 스택 inbox와 outbox를 둔다. add는 inbox.append(x). remove는 outbox가 비어 있으면 inbox의 원소를 모두 pop해서 outbox에 push한 뒤(순서가 뒤집힌다) outbox.pop()을 한다. 각 원소는 inbox에 한 번 들어가고, outbox로 한 번 옮겨지고, 한 번 꺼내진다. 원소 하나당 일정한 횟수의 연산만 하므로 평균 O(1)이다.

11. 함수를 호출할 때마다 매개변수, 지역 변수, 돌아갈 위치가 콜 스택에 쌓인다. 함수가 끝나야 꺼내진다. 순환이 깊어지면 쌓인 프레임이 정해진 크기를 넘어 오류가 난다. 파이썬은 기본 재귀 한도(약 1000)를 넘으면 `RecursionError`를 낸다. 해결 방법: (1) `sys.setrecursionlimit()`으로 한도를 늘린다(실제 메모리 한계에 주의). (2) 직접 만든 스택을 쓰는 반복문으로 바꾼다.

</details>
