# 03-1. Part 2 학생 활동지 - 연결 리스트

학번: ________  이름: ________

## 활동 1. 연산 따라가기

빈 단순 연결 리스트 `fruits`에 다음 연산을 차례로 실행한다. 각 연산 뒤의 리스트를 `head -> ... -> None` 형태로 쓰시오.

| 연산 | 실행 후 리스트 |
|---|---|
| `insert_front('orange')` | |
| `insert_front('apple')` | |
| `insert_after('cherry', head.next)` | |
| `insert_front('pear')` | |
| `delete_after(head)` | |
| `delete_front()` | |

## 활동 2. 시각화 관찰 - 연결을 바꾸는 순서

[연결 리스트 시각화](https://nabilera1.github.io/DSA-in-Python/visualizer/linked-list.html)에서 위치 p = 1, 값 kiwi로 `insert_after(p)`를 실행하고 단계별로 관찰하시오.

1. 파란색으로 바뀌는 첫 번째 화살표는 어느 노드에서 어느 노드로 가는가?
2. 두 번째로 바뀌는 화살표는?
3. 두 단계의 순서를 바꾸면 어떤 일이 생기는지 그림을 그려 설명하시오.

## 활동 3. 코드 빈칸 채우기

이중 연결 리스트에서 노드 `node` 바로 뒤에 새 노드를 넣는 코드를 완성하시오.

```python
def insert_after(self, node, item):
    after = node.next
    new_node = self.Node(item, ______(가)______, ______(나)______)   # Node(item, prev, next)
    after.prev = new_node
    ______(다)______ = new_node
    self.count += 1
```

(가) __________ (나) __________ (다) __________

## 활동 4. 어떤 자료구조를 고를까

다음 상황에 파이썬 리스트(배열)와 연결 리스트 중 무엇이 알맞은지 고르고 이유를 쓰시오.

| 상황 | 선택 | 이유 |
|---|---|---|
| 학생 번호로 성적을 바로 찾아야 한다 | | |
| 음악 재생 목록에서 현재 곡 앞뒤로 곡을 자주 넣고 뺀다 | | |
| 원형으로 앉은 사람들에게 차례를 계속 넘긴다 | | |

## 자기 평가

| 항목 | 잘함 | 보통 | 노력 필요 |
|---|---|---|---|
| 노드 삽입/삭제 시 연결을 바꾸는 순서를 설명할 수 있다 | | | |
| 이중 연결 리스트의 더미 노드가 왜 편리한지 말할 수 있다 | | | |
| 두 포인터로 가운데 노드를 찾는 원리를 설명할 수 있다 | | | |

<details>
<summary>교사용 정답</summary>

- 활동 1: orange -> None / apple -> orange -> None / apple -> orange -> cherry -> None / pear -> apple -> orange -> cherry -> None / pear -> orange -> cherry -> None / orange -> cherry -> None
- 활동 2: (1) 새 노드(kiwi) -> 원래 p의 다음 노드(orange) (2) p(apple) -> 새 노드(kiwi) (3) p.next를 먼저 kiwi로 바꾸면 orange의 위치를 잃어버린다. kiwi.next = p.next가 자기 자신을 가리키게 되어 orange 이후의 노드가 모두 사라진다.
- 활동 3: (가) `node` (나) `after` (다) `node.next`
- 활동 4: 리스트(인덱스로 O(1) 접근) / 연결 리스트(이중 연결 리스트, 현재 위치 앞뒤 삽입/삭제 O(1)) / 원형 연결 리스트(마지막 다음이 처음)

</details>
