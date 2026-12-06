# 09. Part 8 그래프

**학습 목표**

- 그래프의 용어를 이해하고, 인접 행렬과 인접 리스트로 표현할 수 있다.
- DFS와 BFS를 구현하고, 각각이 어떤 문제에 알맞은지 설명할 수 있다.
- 연결 성분과 위상 정렬을 구할 수 있다.
- 최소 신장 트리(크러스컬, 프림)와 최단 경로(다익스트라, 플로이드-워셜) 알고리즘의 원리와 조건을 설명하고 구현할 수 있다.

## 이 단원의 자료

<!-- AUTO:LINKS part08 -->
| 학습 자료 | 바로 가기 |
|---|---|
| 실습 노트북 (자동 채점) | [Colab 에서 열기](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part08_graph_practice.ipynb) / [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/notebooks/part08_graph_practice.ipynb) |
| 단계별 시각화 | [graph.html](https://nabilera1.github.io/DSA-in-Python/visualizer/graph.html) |
| 학생 활동지 | [활동지](09-1-part08-worksheet.md) |
| 예상 시험 문제 | [난이도별 문제](09-2-part08-exam.md) |
| 이 단원 소스코드 전체 (zip) | [part08_graph_code.zip](https://github.com/nabilera1/DSA-in-Python/blob/main/downloads/part08_graph_code.zip) |

**이 단원의 소스코드**

| 파일 | 내용 | 보기 | 내려받기 |
|---|---|---|---|
| `bfs.py` | [프로그램 8-2] 너비 우선 탐색 (BFS, Breadth-First Search) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part08_graph/bfs.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part08_graph/bfs.py) |
| `connected_components.py` | [프로그램 8-3] 연결 성분 (Connected Components) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part08_graph/connected_components.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part08_graph/connected_components.py) |
| `dfs.py` | [프로그램 8-1] 깊이 우선 탐색 (DFS, Depth-First Search) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part08_graph/dfs.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part08_graph/dfs.py) |
| `dijkstra.py` | [프로그램 8-7] 다익스트라 알고리즘 (Dijkstra, 1956 고안 / 1959 발표) - 단일 출발점 최단 경로 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part08_graph/dijkstra.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part08_graph/dijkstra.py) |
| `floyd_warshall.py` | [프로그램 8-8] 플로이드-워셜 알고리즘 (Floyd-Warshall) - 모든 쌍 최단 경로 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part08_graph/floyd_warshall.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part08_graph/floyd_warshall.py) |
| `kruskal.py` | [프로그램 8-5] 크러스컬 알고리즘 (Kruskal, 1956) - 최소 신장 트리(MST) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part08_graph/kruskal.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part08_graph/kruskal.py) |
| `prim.py` | [프로그램 8-6] 프림 알고리즘 (Prim, 1957 / Jarnik, 1930) - 최소 신장 트리 | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part08_graph/prim.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part08_graph/prim.py) |
| `topological_sort.py` | [프로그램 8-4] 위상 정렬 (Topological Sort) | [GitHub](https://github.com/nabilera1/DSA-in-Python/blob/main/code/part08_graph/topological_sort.py) | [원본 파일](https://raw.githubusercontent.com/nabilera1/DSA-in-Python/main/code/part08_graph/topological_sort.py) |

> 내려받기: "원본 파일"을 연 뒤 다른 이름으로 저장하거나, zip 파일을 받는다. 모든 코드는 `python 파일명.py`로 바로 실행된다.
<!-- /AUTO -->

---

## 18차시. 그래프 표현, DFS와 BFS

### 그래프

**그래프** G = (V, E)는 정점(vertex)의 집합 V와 정점을 잇는 간선(edge)의 집합 E로 이루어진다. 지하철 노선도, SNS 친구 관계, 웹 페이지 링크, 도로망이 모두 그래프이다. 지금까지 배운 리스트와 트리도 그래프의 특별한 경우이다.

| 용어 | 뜻 |
|---|---|
| 무방향 / 방향 그래프 | 간선에 방향이 없음 / 있음 |
| 가중치 그래프 | 간선에 비용(거리, 시간)이 있음 |
| 차수 | 정점에 연결된 간선 수 (방향 그래프는 진입 차수, 진출 차수) |
| 경로, 사이클 | 간선을 따라가는 정점의 나열 / 출발점으로 돌아오는 경로 |
| 연결 그래프 | 모든 정점 쌍 사이에 경로가 있음 |
| DAG | 사이클이 없는 방향 그래프 |

### 표현 방법

| 표현 | 메모리 | 간선 (u, v) 확인 | u의 이웃 모두 보기 | 알맞은 경우 |
|---|---|---|---|---|
| 인접 행렬 `matrix[u][v]` | O(N^2) | O(1) | O(N) | 정점이 적고 간선이 많을 때 (플로이드-워셜) |
| 인접 리스트 `graph[u] = [v, ...]` | O(N + M) | O(차수) | O(차수) | 대부분의 대회 문제 |

```python
size, edge_list = 4, [(1, 2), (1, 3), (2, 4)]
graph = [[] for _ in range(size + 1)]          # 정점 번호가 1부터일 때
for first, second in edge_list:
    graph[first].append(second)
    graph[second].append(first)                 # 무방향이면 양쪽 모두
```

### DFS (깊이 우선 탐색)

갈 수 있는 데까지 깊이 들어갔다가 막히면 되돌아온다. 순환이나 스택으로 구현한다.

```python
def dfs(graph, vertex, visited, order):
    visited[vertex] = True
    order.append(vertex)
    for neighbor in graph[vertex]:
        if not visited[neighbor]:
            dfs(graph, neighbor, visited, order)
```

### BFS (너비 우선 탐색)

시작점에서 가까운 정점부터 방문한다. 큐를 사용한다. **가중치가 없는 그래프의 최단 거리(간선 수)** 를 구하는 기본 도구이다.

```python
from collections import deque

def bfs_distance(graph, start):
    distance = [-1] * len(graph)
    distance[start] = 0
    queue = deque([start])
    while queue:
        vertex = queue.popleft()
        for neighbor in graph[vertex]:
            if distance[neighbor] == -1:          # 큐에 넣을 때 방문 표시
                distance[neighbor] = distance[vertex] + 1
                queue.append(neighbor)
    return distance
```

두 탐색 모두 인접 리스트로 O(N + M)이다. 교재 예제 그래프에서 DFS 순서는 0 2 3 9 8 1 4 5 7 6, BFS 순서는 0 2 1 3 9 8 4 5 7 6이다. [그래프 시각화](https://nabilera1.github.io/DSA-in-Python/visualizer/graph.html)에서 DFS의 호출 스택과 BFS의 큐를 비교해 보자.

> **원본 코드 수정 사항.** 원본 프로그램 8-2의 BFS는 `queue.pop(0)`을 사용한다. 정점이 많으면 O(N^2)이 되므로 `deque.popleft()`로 바꾸었다.

### 18차시 확인 퀴즈

1. 정점 5개가 일렬로 연결된 그래프(1-2-3-4-5)에서 3번부터 BFS를 하면, 거리가 2인 정점은?
2. 미로에서 출발점부터 도착점까지 '최소 이동 칸 수'를 구할 때 DFS와 BFS 중 무엇을 써야 하는가?

<details>
<summary>정답과 해설</summary>

1. 1번과 5번.
2. BFS. BFS는 가까운 칸부터 방문하므로 처음 도착한 순간이 최단 거리이다. DFS는 처음 찾은 경로가 최단이라는 보장이 없다.

</details>

---

## 19차시. 연결 성분과 위상 정렬

### 연결 성분

무방향 그래프에서 서로 오갈 수 있는 정점들의 최대 묶음이다. 방문하지 않은 정점에서 DFS(또는 BFS)를 시작할 때마다 성분이 하나씩 생긴다. 교재 예제(정점 15개)의 연결 성분은 3개이다.

### 위상 정렬

선수 과목처럼 '먼저 해야 하는 일'이 있을 때, 모든 간선 u -> v에 대해 u가 v보다 앞에 오도록 정점을 나열한다. 사이클이 없는 방향 그래프(DAG)에서만 가능하고, 답이 여러 개일 수 있다.

| 방법 | 아이디어 |
|---|---|
| DFS (교재) | DFS가 끝나는 순서(더 갈 곳이 없어진 순서)대로 모은 뒤 뒤집는다 |
| Kahn 알고리즘 | 진입 차수가 0인 정점을 큐에서 하나씩 꺼내고, 그 정점에서 나가는 간선을 지운다 |

Kahn 알고리즘에서 꺼낸 정점이 N개보다 적으면 사이클이 있다는 뜻이다. 큐 대신 최소 힙을 쓰면 '가능한 것 중 번호가 가장 작은 것부터' 고를 수 있다(코딩 테스트 P8-4).

### 19차시 확인 퀴즈

1. 간선이 A->B, A->C, B->D, C->D인 그래프의 위상 순서를 두 가지 쓰시오.
2. 방향 그래프에 사이클이 있으면 Kahn 알고리즘은 어떻게 끝나는가?

<details>
<summary>정답과 해설</summary>

1. A B C D, A C B D.
2. 사이클에 속한 정점들은 진입 차수가 0이 되지 않아 큐에 들어가지 못한다. 그래서 꺼낸 정점 수가 N보다 적은 채로 끝난다.

</details>

---

## 20차시. 최소 신장 트리

**신장 트리**는 그래프의 모든 정점을 연결하는, 간선 N-1개짜리 트리이다. 그중 가중치 합이 가장 작은 것을 **최소 신장 트리(MST)** 라 한다. 모든 도시를 가장 적은 비용의 도로로 잇는 문제, 통신망을 가장 싸게 설계하는 문제가 MST이다. 두 알고리즘 모두 '지금 가장 좋아 보이는 것을 고르는' **그리디** 방법이고, MST에서는 그리디가 항상 최적이라는 것이 증명되어 있다.

### 크러스컬 알고리즘 (1956)

간선을 가중치가 작은 순서로 보면서, **사이클을 만들지 않으면** 트리에 넣는다. 사이클 판정에는 **Union-Find(서로소 집합)** 를 쓴다.

```python
def find(vertex):
    if parent[vertex] != vertex:
        parent[vertex] = find(parent[vertex])     # 경로 압축
    return parent[vertex]
```

두 끝 정점의 대표(find 결과)가 같으면 이미 연결되어 있으므로 그 간선은 버린다. 전체 시간은 간선 정렬 O(M log M)이 결정한다.

### 프림 알고리즘 (1957, 야르니크 1930)

정점 하나에서 출발해, '트리 안과 트리 밖을 잇는 간선' 중 가장 가벼운 것을 골라 그 끝 정점을 트리에 넣는다. 배열로 구현하면 O(N^2), 우선순위 큐로 구현하면 O(M log N)이다.

교재 예제 그래프(정점 7개)의 MST 가중치 합은 크러스컬과 프림 모두 **25**이다. 시각화에서 크러스컬이 간선을 버리는 순간(빨간 점선)과 프림의 dist 표가 바뀌는 순간을 확인해 보자.

### 20차시 확인 퀴즈

1. 정점 N개인 연결 그래프의 최소 신장 트리의 간선 수는?
2. 크러스컬 알고리즘에서 간선 (u, v)를 넣으면 사이클이 생기는지 판단하는 방법은?

<details>
<summary>정답과 해설</summary>

1. N - 1개.
2. find(u)와 find(v)가 같은지 확인한다. 같으면 u와 v가 이미 같은 트리에 있으므로 간선을 넣으면 사이클이 생긴다.

</details>

---

## 21차시. 최단 경로

### 다익스트라 알고리즘 (1956 고안, 1959 발표)

한 출발점에서 모든 정점까지의 최단 거리를 구한다. **간선 가중치가 모두 0 이상**이어야 한다.

1. dist[출발점] = 0, 나머지는 무한대로 둔다.
2. 아직 확정되지 않은 정점 중 dist가 가장 작은 정점 u를 **확정**한다.
3. u의 이웃 w에 대해 dist[u] + weight(u, w) < dist[w]이면 갱신한다(**간선 완화**).
4. 모든 정점이 확정될 때까지 2~3을 반복한다.

```python
import heapq

def dijkstra(graph, source):
    dist = [float('inf')] * len(graph)
    dist[source] = 0
    heap = [(0, source)]
    while heap:
        cost, vertex = heapq.heappop(heap)
        if cost > dist[vertex]:
            continue                              # 이미 더 짧은 거리로 처리된 낡은 항목
        for neighbor, weight in graph[vertex]:
            if cost + weight < dist[neighbor]:
                dist[neighbor] = cost + weight
                heapq.heappush(heap, (dist[neighbor], neighbor))
    return dist
```

교재 프로그램 8-7은 매번 배열 전체에서 최솟값을 찾으므로 O(N^2)이다. 우선순위 큐를 쓰면 O((N + M) log N)이다. 음수 간선이 있으면 이미 확정한 거리가 나중에 더 줄어들 수 있어 다익스트라를 쓸 수 없다. 이때는 벨만-포드 알고리즘(O(NM))을 쓴다.

### 플로이드-워셜 알고리즘

**모든 정점 쌍**의 최단 거리를 동적 계획법으로 구한다.

```python
for via in range(size):                     # 경유 정점이 가장 바깥!
    for src in range(size):
        for dst in range(size):
            dist[src][dst] = min(dist[src][dst], dist[src][via] + dist[via][dst])
```

O(N^3)이라 정점이 수백 개 이하일 때 쓴다. 음수 간선을 허용하지만 음수 사이클은 안 된다. 실행 후 dist[i][i] < 0이면 음수 사이클이 있다.

> **원본 코드 수정 사항.** 원본 프로그램 8-8은 무한대로 `sys.maxsize`를 썼다. 파이썬 정수는 넘치지 않지만, `maxsize + (-3)`처럼 무한대에 음수를 더하면 무한대보다 작은 값이 나온다. 그러면 갈 수 없는 경로가 갈 수 있는 것처럼 계산될 위험이 있다. 이 책의 코드는 `float('inf')`를 쓰고, 무한대인 경로는 더하지 않는다.

### 21차시 확인 퀴즈

1. 다익스트라에서 "이미 확정된 정점의 거리는 다시 줄어들지 않는다"는 사실은 어떤 조건 때문에 성립하는가?
2. 도시 100개 사이의 모든 쌍 최단 거리를 구할 때 플로이드-워셜의 연산 횟수는 대략 몇 번인가?

<details>
<summary>정답과 해설</summary>

1. 간선 가중치가 0 이상이라는 조건. 다른 정점을 거쳐 돌아오면 거리가 늘어나기만 하기 때문이다.
2. 100^3 = 1,000,000번.

</details>

### Part 8 코딩 테스트

<!-- AUTO:CODING P8-1 P8-2 P8-3 P8-4 P8-5 P8-6 -->
#### [P8-1] DFS와 BFS (난이도: 하)

관련 문제: 백준 1260 DFS와 BFS

정점 `size`개(1번부터 `size`번)와 무방향 간선 목록 `edges`가 주어진다(같은 간선이 여러 번 나오거나 자기 자신으로 가는 간선이 있을 수 있다).
`start`에서 DFS와 BFS로 방문한 순서를 `[DFS 순서, BFS 순서]`로 반환하라.
방문할 수 있는 정점이 여러 개이면 **번호가 작은 정점부터** 방문한다.

| 입력 | 출력 |
|---|---|
| `4, [[1, 2], [1, 3], [1, 4], [2, 4], [3, 4]], 1` | `[[1, 2, 4, 3], [1, 2, 3, 4]]` |
| `5, [[5, 4], [4, 3], [3, 2], [2, 1]], 3` | `[[3, 2, 1, 4, 5], [3, 2, 4, 1, 5]]` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part08_graph_practice.ipynb)에서 `P8-1` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
from collections import deque

def dfs_bfs(size, edges, start):
    graph = [[] for _ in range(size + 1)]
    for first, second in edges:
        graph[first].append(second)
        graph[second].append(first)
    for neighbors in graph:
        neighbors.sort()                      # 번호가 작은 정점부터 방문

    visited = [False] * (size + 1)
    dfs_order = []

    def dfs(vertex):
        visited[vertex] = True
        dfs_order.append(vertex)
        for neighbor in graph[vertex]:
            if not visited[neighbor]:
                dfs(neighbor)

    dfs(start)

    visited = [False] * (size + 1)
    bfs_order = []
    queue = deque([start])
    visited[start] = True
    while queue:
        vertex = queue.popleft()
        bfs_order.append(vertex)
        for neighbor in graph[vertex]:
            if not visited[neighbor]:
                visited[neighbor] = True      # 큐에 넣을 때 방문 표시
                queue.append(neighbor)
    return [dfs_order, bfs_order]
```

무방향 그래프이므로 간선마다 양쪽에 추가한다. 이웃을 정렬해 두면 '작은 번호부터' 조건이 자동으로 지켜진다.
BFS에서 '꺼낼 때'가 아니라 '넣을 때' 방문 표시를 해야 같은 정점이 큐에 여러 번 들어가지 않는다. 두 탐색 모두 O(N + M)이다.

</details>

#### [P8-2] 연결 요소의 개수 (난이도: 중)

관련 문제: 백준 11724 연결 요소의 개수

정점 `size`개(1번부터)와 무방향 간선 목록 `edges`가 주어진다. 연결 요소(연결 성분)의 개수를 반환하라.
(정점과 간선 모두 최대 100,000개, 한 줄로 길게 이어진 그래프도 있으므로 재귀 깊이에 주의)

| 입력 | 출력 |
|---|---|
| `6, [[1, 2], [2, 5], [5, 1], [3, 4], [4, 6]]` | `2` |
| `3, []` | `3` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part08_graph_practice.ipynb)에서 `P8-2` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
from collections import deque

def count_components(size, edges):
    graph = [[] for _ in range(size + 1)]
    for first, second in edges:
        graph[first].append(second)
        graph[second].append(first)
    visited = [False] * (size + 1)
    count = 0
    for start in range(1, size + 1):
        if visited[start]:
            continue
        count += 1                            # 새 연결 요소 발견
        visited[start] = True
        queue = deque([start])
        while queue:
            vertex = queue.popleft()
            for neighbor in graph[vertex]:
                if not visited[neighbor]:
                    visited[neighbor] = True
                    queue.append(neighbor)
    return count
```

방문하지 않은 정점에서 탐색을 시작할 때마다 연결 요소가 하나 늘어난다. 10만 개 정점이 한 줄로 이어지면
재귀 DFS의 깊이가 10만이 되어 파이썬에서 위험하다. 그래서 BFS(또는 스택을 쓰는 반복 DFS)를 썼다.
크러스컬에서 쓰는 Union-Find로도 풀 수 있다. 합쳐질 때마다 개수를 1씩 줄이면 된다.

</details>

#### [P8-3] 미로 탐색 (난이도: 중)

관련 문제: 백준 2178 미로 탐색

'1'은 이동할 수 있는 칸, '0'은 벽인 미로가 문자열 리스트 `maze`로 주어진다. (0, 0)에서 출발해 오른쪽 아래 끝 칸으로 가려 한다.
상하좌우로만 움직일 때 지나야 하는 **칸 수의 최솟값**(출발 칸과 도착 칸 포함)을 반환하라. 도착할 수 없으면 -1을 반환한다.

| 입력 | 출력 |
|---|---|
| `['101111', '101010', '101011', '111011']` | `15` |
| `['10', '01']` | `-1` |
| `['11', '11']` | `3` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part08_graph_practice.ipynb)에서 `P8-3` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
from collections import deque

def maze_shortest(maze):
    rows, cols = len(maze), len(maze[0])
    steps = [[0] * cols for _ in range(rows)]      # 0 이면 아직 방문하지 않음
    steps[0][0] = 1
    queue = deque([(0, 0)])
    while queue:
        row, col = queue.popleft()
        for d_row, d_col in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            next_row, next_col = row + d_row, col + d_col
            if (0 <= next_row < rows and 0 <= next_col < cols
                    and maze[next_row][next_col] == '1' and steps[next_row][next_col] == 0):
                steps[next_row][next_col] = steps[row][col] + 1
                queue.append((next_row, next_col))
    return steps[rows - 1][cols - 1] if steps[rows - 1][cols - 1] else -1
```

격자 BFS는 대회에 가장 많이 나오는 그래프 유형이다. 칸이 정점이고 인접한 칸 사이가 간선이다.
BFS는 가까운 칸부터 방문하므로 처음 도착할 때 기록한 값이 최단 거리이다. 방향 벡터 `(1,0), (-1,0), (0,1), (0,-1)`과
경계 검사를 함께 기억해 두자. 시간 복잡도는 칸 수에 비례한다(O(R x C)).

</details>

#### [P8-4] 줄 세우기 (위상 정렬) (난이도: 중)

관련 문제: 백준 2252 줄 세우기 / 1766 문제집

학생 `size`명(1번부터)과 키 비교 결과 `edges`가 주어진다. `[a, b]`는 a가 b보다 앞에 서야 한다는 뜻이다(사이클은 없다).
조건을 만족하는 줄 세우기 순서를 반환하라. 답이 여러 가지이면 **앞에 설 수 있는 학생 중 번호가 가장 작은 학생**을 먼저 세운다.

| 입력 | 출력 |
|---|---|
| `3, [[1, 3], [2, 3]]` | `[1, 2, 3]` |
| `4, [[4, 2], [3, 1]]` | `[3, 1, 4, 2]` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part08_graph_practice.ipynb)에서 `P8-4` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
import heapq

def topo_order(size, edges):
    graph = [[] for _ in range(size + 1)]
    indegree = [0] * (size + 1)
    for before, after in edges:
        graph[before].append(after)
        indegree[after] += 1
    ready = [student for student in range(1, size + 1) if indegree[student] == 0]
    heapq.heapify(ready)                         # 설 수 있는 학생 중 가장 작은 번호를 먼저
    order = []
    while ready:
        student = heapq.heappop(ready)
        order.append(student)
        for after in graph[student]:
            indegree[after] -= 1
            if indegree[after] == 0:
                heapq.heappush(ready, after)
    return order
```

Kahn 알고리즘에서 큐 대신 최소 힙을 쓰면 '가능한 학생 중 번호가 가장 작은 학생'을 고를 수 있다. O((N + M) log N)이다.
꺼낸 학생 수가 N보다 적으면 사이클이 있다는 뜻이다. 이 성질을 이용해 사이클을 판정할 수도 있다.

</details>

#### [P8-5] 최단 경로 (다익스트라) (난이도: 상)

관련 문제: 백준 1753 최단경로

정점 `size`개(1번부터)와 방향 간선 `[u, v, w]` 목록 `edges`(u에서 v로 가는 가중치 w >= 1, 같은 두 정점 사이에 여러 간선이 있을 수 있다),
시작 정점 `start`가 주어진다. 각 정점(1번부터 `size`번)까지의 최단 거리를 리스트로 반환하라. 갈 수 없으면 -1이다.
(정점 <= 20,000, 간선 <= 200,000)

| 입력 | 출력 |
|---|---|
| `5, [[5, 1, 1], [1, 2, 2], [1, 3, 3], [2, 3, 4], [2, 4, 5], [3, 4, 6]], 1` | `[0, 2, 3, 7, -1]` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part08_graph_practice.ipynb)에서 `P8-5` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
import heapq

def shortest_paths(size, edges, start):
    graph = [[] for _ in range(size + 1)]
    for source, target, weight in edges:
        graph[source].append((target, weight))
    INF = float('inf')
    dist = [INF] * (size + 1)
    dist[start] = 0
    heap = [(0, start)]
    while heap:
        cost, vertex = heapq.heappop(heap)
        if cost > dist[vertex]:          # 이미 더 짧은 거리로 처리된 낡은 항목은 건너뛴다
            continue
        for neighbor, weight in graph[vertex]:
            new_cost = cost + weight
            if new_cost < dist[neighbor]:
                dist[neighbor] = new_cost
                heapq.heappush(heap, (new_cost, neighbor))
    return [value if value != INF else -1 for value in dist[1:]]
```

교재 프로그램 8-7은 최솟값 정점을 배열에서 찾아 O(N^2)이다. 정점이 2만 개이면 4억 번의 반복이 필요하다.
heapq를 쓰면 O((N + M) log N)이다. `if cost > dist[vertex]: continue`는 '지연 삭제' 기법이다.
거리가 갱신될 때마다 새 항목을 넣고, 낡은 항목은 꺼낼 때 무시한다. 이 한 줄이 없으면 최악의 경우 매우 느려진다.

</details>

#### [P8-6] 최소 스패닝 트리 (난이도: 상)

관련 문제: 백준 1197 최소 스패닝 트리

연결된 무방향 그래프의 정점 수 `size`(1번부터)와 간선 `[a, b, w]` 목록 `edges`가 주어진다(가중치는 음수일 수도 있다).
최소 신장 트리의 가중치 합을 반환하라. 크러스컬 또는 프림 알고리즘을 사용한다.

| 입력 | 출력 |
|---|---|
| `3, [[1, 2, 1], [2, 3, 2], [1, 3, 3]]` | `3` |
| `7, [[1, 2, 9], [1, 3, 10], [2, 4, 10], [2, 5, 5], [2, 7, 3], [3, 4, 9], [3, 5, 7], [3, 6, 2], [4, 6, 4], [4, 7, 8], [5, 7, 1], [6, 7, 6]]` | `25` |

자동 채점: [Colab 실습 노트북](https://colab.research.google.com/github/nabilera1/DSA-in-Python/blob/main/notebooks/part08_graph_practice.ipynb)에서 `P8-6` 문제를 풀고 채점 셀을 실행한다.

<details>
<summary>모범 답안과 풀이 보기</summary>

```python
def mst_weight(size, edges):
    parent = list(range(size + 1))

    def find(vertex):
        root = vertex
        while parent[root] != root:          # 대표 찾기
            root = parent[root]
        while parent[vertex] != root:        # 경로 압축 (반복문 버전)
            parent[vertex], vertex = root, parent[vertex]
        return root

    total, used = 0, 0
    for first, second, weight in sorted(edges, key=lambda edge: edge[2]):
        root_a, root_b = find(first), find(second)
        if root_a != root_b:                 # 사이클을 만들지 않으면 채택
            parent[root_b] = root_a
            total += weight
            used += 1
            if used == size - 1:
                break
    return total
```

크러스컬 알고리즘이다. 간선 정렬에 O(M log M)이 들고, 경로 압축을 한 Union-Find는 연산 하나가 거의 상수 시간이다.
find를 재귀로 쓰면 압축 전에 경로가 길 때 재귀 한도에 걸릴 수 있어 반복문으로 썼다.
음수 가중치가 있어도 MST 알고리즘은 그대로 동작한다. 다익스트라와 다른 점이다.

</details>
<!-- /AUTO -->

---

## 대회에서는 이렇게 나온다

그래프는 정보올림피아드, ICPC, 기업 코딩 테스트에서 가장 많이 나오는 주제이다.

| 유형 | 핵심 | 대표 문제 (백준) |
|---|---|---|
| 탐색 기본 | DFS, BFS | 1260 DFS와 BFS, 2606 바이러스 |
| 연결 요소 | 탐색 횟수 세기 | 11724 연결 요소의 개수, 2667 단지번호붙이기 |
| 격자 BFS | 칸 = 정점, 방향 벡터 | 2178 미로 탐색, 7576 토마토(시작점이 여러 개) |
| 상태 BFS | 위치 + 추가 상태 | 1697 숨바꼭질, 2206 벽 부수고 이동하기 |
| 위상 정렬 | Kahn + 큐/힙 | 2252 줄 세우기, 1766 문제집, 1005 ACM Craft |
| MST | 크러스컬 + Union-Find | 1197 최소 스패닝 트리, 1717 집합의 표현 |
| 최단 경로 | 다익스트라(heapq), 플로이드 | 1753 최단경로, 1916 최소비용 구하기, 11404 플로이드 |
| 음수 간선 | 벨만-포드 | 11657 타임머신 |

**흔한 실수**

- 재귀 DFS의 깊이가 10만이 넘어 재귀 한도에 걸린다. BFS나 스택 DFS로 바꾼다.
- BFS에서 큐에서 꺼낼 때 방문 표시를 해서 같은 정점이 큐에 여러 번 들어간다.
- 다익스트라에서 낡은 항목을 건너뛰는 `if cost > dist[vertex]: continue`를 빠뜨린다.
- 플로이드-워셜의 반복문 순서를 바꿔 경유 정점을 가장 안쪽에 둔다.

---

## 이야기: 카페 테라스의 20분

![다익스트라의 카페](../assets/illustrations/part08_dijkstra.png)

1956년 어느 날 아침, 암스테르담 수학 센터의 젊은 프로그래머 에츠허르 다익스트라(Edsger W. Dijkstra)는 약혼자와 쇼핑을 하다 지쳐 카페 테라스에 앉아 커피를 마셨다. 그는 새로 만든 컴퓨터 ARMAC를 시연할 문제를 고민하고 있었다. 컴퓨터를 모르는 사람도 이해할 수 있는 문제여야 했다. 그래서 고른 문제가 "로테르담에서 흐로닝언까지 가는 가장 짧은 길은?"이었다. 그는 그 자리에서 **20분 만에** 최단 경로 알고리즘을 설계했다. 종이와 연필도 없이 머릿속으로만 생각했다. 그는 2001년 인터뷰에서 "종이와 연필이 없으면 피할 수 있는 복잡함을 모두 피할 수밖에 없다"고 말했다. 알고리즘은 3년 뒤인 1959년 단 3쪽짜리 논문으로 발표되었다. 다익스트라는 1972년 튜링상을 받았다.

그래프 이론의 시작은 더 오래되었다. 1736년 레온하르트 오일러는 쾨니히스베르크의 일곱 다리를 한 번씩만 건너 모두 지나갈 수 있는지를 따져, 육지를 점으로, 다리를 선으로 바꾸어 생각했다. 이것이 그래프 이론의 출발점으로 알려져 있다.

**70년 만의 새 기록.** 다익스트라 알고리즘은 오랫동안 최단 경로의 기준이었다. 2024년에는 하웁러(B. Haeupler) 등이 우선순위 큐를 잘 고르면 다익스트라 알고리즘이 어떤 그래프에서도 사실상 가장 좋은 방법이라는 것('보편적 최적성')을 증명했다(FOCS 2024 최우수 논문). 그런데 2025년, 칭화대의 두안란(Duan Ran) 연구팀은 방향 그래프에서 O(M log^(2/3) N) 시간에 동작하는 결정론적 알고리즘을 발표했다. 최단 경로를 구하려면 정점을 거리 순으로 '정렬'해야 해서 넘을 수 없다고 여겨지던 **정렬 장벽**을 처음으로 넘어선 것이다. 이 논문은 STOC 2025 최우수 논문상을 받았다. 다만 대회와 실무에서는 지금도 heapq를 쓰는 다익스트라가 표준이다.

**AI와 연결하기.** 1968년 스탠퍼드 연구소(SRI)의 하트, 닐슨, 라파엘은 이동 로봇 '셰이키(Shakey)'가 길을 찾을 수 있도록 다익스트라 알고리즘에 '목표까지 남은 거리의 추정값'을 더한 **A\* 알고리즘**을 만들었다. 지금도 게임 캐릭터와 로봇의 길 찾기에 쓰인다. 구글 검색의 출발점인 **페이지랭크**(1998)는 웹을 거대한 그래프로 보고 링크를 따라 중요도를 계산했다. 오늘날에는 분자 구조나 교통망처럼 그래프 모양의 데이터를 직접 학습하는 **그래프 신경망(GNN)** 도 활발히 연구되고 있다.

---

## 정리

- 그래프는 인접 리스트로 표현하는 것이 기본이다. DFS와 BFS는 O(N + M)이고, BFS는 가중치 없는 최단 거리를 구한다.
- 연결 성분은 탐색을 시작한 횟수이다. 위상 정렬은 DAG에서 Kahn 알고리즘으로 구한다.
- MST: 크러스컬(간선 정렬 + Union-Find), 프림(정점 확장 + 우선순위 큐).
- 최단 경로: 다익스트라(음수 간선 없음, heapq), 벨만-포드(음수 간선), 플로이드-워셜(모든 쌍, N^3).

**참고 자료**: E. W. Dijkstra, "A note on two problems in connexion with graphs", Numerische Mathematik 1, 1959. / P. Frana, "An Interview with Edsger W. Dijkstra", Communications of the ACM, 2010. / B. Haeupler 외, "Universal Optimality of Dijkstra via Beyond-Worst-Case Heaps", FOCS 2024. / R. Duan 외, "Breaking the Sorting Barrier for Directed Single-Source Shortest Paths", STOC 2025 (arXiv:2504.17033). / P. E. Hart, N. J. Nilsson, B. Raphael, "A Formal Basis for the Heuristic Determination of Minimum Cost Paths", 1968.
