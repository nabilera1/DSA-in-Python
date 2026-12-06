# 원본 소스코드 검토 노트 (교사용)

교재 「[개정판] 파이썬과 함께하는 자료구조의 이해」의 Part별 프로그램 41개를 한 줄씩 실행하고 무작위 입력으로 시험해 보았습니다. 아래 표는 그 결과입니다. 수정한 코드는 `code/` 폴더에 있고, 모든 수정본은 `tests/test_all.py`의 무작위 비교 테스트(정렬은 `sorted()`, 탐색 트리는 `dict`, 최단 경로는 플로이드-워셜과 서로 비교)를 통과했습니다.

수정한 뒤에도 교재 예제의 출력값은 원본과 똑같이 나오는지 하나씩 대조했습니다. 예를 들어 힙, BST, AVL의 순회 순서, 해시 테이블 배치, MST 가중치 25, 위상 정렬 결과가 원본과 같습니다. 그래서 교재와 PPT를 그대로 쓰면서 이 코드를 함께 써도 학생이 혼란을 겪지 않습니다.

## 1. 실제 오류(버그)

| 프로그램 | 문제 | 증상 | 수정 |
|---|---|---|---|
| 2-1,2 slist.py | 생성자의 `self.size = 0`이 같은 이름의 메서드 `size()`를 덮어씀 | `s.size()` 호출 시 `TypeError: 'int' object is not callable` | 속성 이름을 `count`로 바꿈 |
| 2-1,2 slist.py | `delete_after`가 빈 리스트 메시지를 출력한 뒤에도 계속 진행함. `p`가 마지막 노드이면 `None.next`에 접근함 | `AttributeError` | 예외를 발생시키고 즉시 종료 |
| 2-3,4 dlist.py | slist와 같은 `size` 덮어쓰기 문제. 빈 리스트에서 `delete(head.next)`를 하면 더미 tail이 삭제됨 | 리스트 구조가 깨짐 | `count`로 이름 변경, 더미 노드 삭제 방지 |
| 5-1,2 bst.py | `n.vlaue = value` 오타 | 같은 키를 다시 넣어도 값이 갱신되지 않음. 오류 메시지가 나지 않아 찾기 어려움 | `node.value`로 수정 |
| 5-1,2 bst.py / 5-3,4 avl.py | 빈 트리에서 `delete_min` 호출 시 메시지만 출력하고 계속 진행 | `AttributeError` | `return` 추가 |
| 5-3,4 avl.py | `preorder`, `inorder`가 `None` 검사를 하지 않음 | 빈 트리 순회 시 오류 | `None` 검사 추가 |
| 6-1,2 linear_prob.py | `delete`에서 `j`를 먼저 증가시킨 뒤 위치를 계산함 | 초기 위치 다음 칸(+1)을 건너뛰어 같은 클러스터의 키를 못 지움. 테이블이 가득 차면 무한 루프 | 조사 순서를 생성기로 통일 |
| 6-1,2 linear_prob.py | `put`이 삭제 표시(`$`) 칸을 만나면 그 자리에 바로 저장함 | 같은 키가 뒤쪽 칸에 이미 있으면 중복 저장 | 빈칸까지 확인한 뒤 첫 삭제 칸에 저장 |
| 7-4 heap_sort.py | `downheap`이 매개변수가 아닌 전역 변수 `a`를 사용함 | 다른 이름의 리스트를 넘기면 엉뚱한 리스트를 정렬하거나 `NameError` 발생 | 리스트를 매개변수로 전달 |
| 8-5 kruskal.py | 그래프가 연결되어 있지 않으면 간선이 바닥난 뒤에도 `pop(0)`을 계속 호출함 | `IndexError` | `for` 문으로 간선을 순회 |
| 8-6 prim.py / 8-7 dijkstra.py | 도달할 수 없는 정점이 있으면 `m = -1`인 채로 `visited[-1]`을 바꿈. 다익스트라의 경로 출력은 `previous`가 `None`이라 무한 루프 | 결과가 틀리거나 프로그램이 멈추지 않음 | 도달 불가 처리 추가 |
| 8-4 topological_sort.py | 파일 맨 앞에 BOM 문자(U+FEFF)가 있음 | 일부 환경에서 `SyntaxError` | 제거 |

## 2. 결과는 맞지만 학습에 오해를 줄 수 있는 부분

| 프로그램 | 내용 | 수업에서 짚어 줄 점 |
|---|---|---|
| 7-2 insertion_sort.py | 안쪽 반복에 `break`가 없음 | 이미 정렬된 입력에서도 O(N^2)가 됨. "삽입 정렬의 최선은 O(N)"이라는 이론과 맞지 않음. **가장 중요한 수정 사항** |
| 7-3 shell_sort.py | 간격 4와 1만 사용 | 큰 입력에서는 사실상 삽입 정렬과 비슷해짐. 3h+1 수열을 N에 맞게 시작하도록 수정 |
| 3-3 list_queue.py, 4-1 levelorder, 8-2 bfs.py | `list.pop(0)`(O(N))으로 큐를 구현 | 대회에서 시간 초과의 흔한 원인. `collections.deque`의 `popleft()`를 쓰도록 안내 |
| 8-5 kruskal.py | `weights.pop(0)`을 반복 호출 | 전체가 O(M^2)가 됨 |
| 4-1,2 binary_tree.py | 생성자는 `self._root`를 만들지만 실제 루트는 `t.root`에 저장됨 | 동작은 하지만 속성이 두 개 생김 |
| 6-5,6 rand_prob.py | `random.seed(1000)`으로 전역 난수 상태를 계속 초기화 | 프로그램의 다른 곳에서 쓰는 random에도 영향을 줌(부작용). `random.Random(1000)` 사용 |
| 6-3,4 quad_prob.py | 시도 횟수 20을 고정 상수로 씀 | 테이블 크기와 무관함. 크기 M 기준으로 변경 |
| 6-6 chaining.py | 테이블을 `size+1` 칸으로 생성 | 마지막 한 칸이 사용되지 않음 |
| 7-8 lsd_sort.py | 누적 계산이 `range(1, R)` | 정확히는 `range(1, R+1)`. 예제 데이터에서는 결과가 같음 |
| 8-8 floyd_warshall.py | 무한대로 `sys.maxsize`를 씀 | 파이썬 정수는 넘치지 않지만 `maxsize + (-3)`처럼 음수 간선과 더하면 무한대보다 작아짐. `float('inf')`를 쓰고 무한대끼리는 더하지 않도록 함 |
| 1-1 클래스.py | 매개변수 이름 `id` | 내장 함수 `id()`를 가림. `student_id`로 변경 |
| 1-5 섬관광.py | 함수 이름 `map()` | 내장 함수 `map`을 가림. `build_map()`으로 변경 |
| 4-3,4 binary_heap.py | `downheap` 주석이 "올라가며"로 되어 있음 | "내려가며"의 오타 |

## 3. 변수 이름 규칙

`a`, `b`, `n`, `p`, `t`처럼 한 글자로 된 이름은 의미가 드러나는 이름으로 바꿨습니다. 너무 길어지지 않도록 다음 기준을 따랐습니다.

| 원본 | 수정 | 원본 | 수정 |
|---|---|---|---|
| `a` (리스트) | `values`, `heap`, `keys` | `p` (노드) | `current`, `prev_node` |
| `i, j` (반복) | `front`, `scan`, `left`, `right` | `t` (임시 노드) | `removed`, `before`, `after` |
| `k` (자식 인덱스) | `child` | `m` (선택된 정점) | `current` |
| `D` (거리) | `dist` | `g` (그래프) | `graph` |
| `wt` | `weight` | `N` (크기) | `size`, `capacity` |

## 4. 확인 방법

```bash
python tests/test_all.py
```

모든 그룹이 "통과"로 표시되면 정상입니다.
