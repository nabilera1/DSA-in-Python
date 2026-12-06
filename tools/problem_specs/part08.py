PART = {'no': 8, 'title': '그래프', 'slug': 'part08_graph',
        'page': 'pages/09-part08-graph.md'}

RECAP = """
- **그래프 표현**: 인접 행렬(N x N, 간선 확인 O(1), 메모리 O(N^2)), 인접 리스트(메모리 O(N + M), 대회 표준)
- **DFS**(스택/재귀), **BFS**(큐): 모두 O(N + M). BFS는 가중치 없는 그래프의 최단 거리를 구한다.
- **연결 성분**: 방문하지 않은 정점에서 탐색을 시작할 때마다 성분이 하나씩 생긴다.
- **위상 정렬**: DAG에서 간선 방향을 지키는 순서. DFS 후위 순서를 뒤집거나 Kahn 알고리즘(진입 차수 0인 정점부터)을 쓴다.
- **최소 신장 트리**: 크러스컬(간선 정렬 + Union-Find), 프림(정점 확장 + 우선순위 큐)
- **최단 경로**: 다익스트라(음수 간선 없음, heapq로 O(M log N)), 벨만-포드(음수 간선 허용), 플로이드-워셜(모든 쌍, O(N^3))
- 이 단원의 문제에서 정점 번호는 **1부터 N까지**이다(대회 입력 형식과 같다).
"""

QUIZ = [
    {'q': '정점 1,000개, 간선 5,000개인 희소 그래프를 저장할 때 더 알맞은 표현은?',
     'options': ['인접 행렬', '인접 리스트', '둘 다 메모리가 같다', '간선 리스트만 가능'], 'answer': 'B',
     'explain': '인접 행렬은 1,000,000칸이 필요하다. 인접 리스트는 정점과 간선 수에 비례해 약 11,000칸이면 된다.'},
    {'q': '가중치가 없는 그래프에서 두 정점 사이의 최소 간선 수를 구하는 가장 알맞은 방법은?',
     'options': ['DFS', 'BFS', '크러스컬', '위상 정렬'], 'answer': 'B',
     'explain': 'BFS 는 시작점에서 거리 1, 2, 3 ... 순서로 방문하므로 처음 도달한 순간이 최단 거리이다.'},
    {'q': '다익스트라 알고리즘을 쓸 수 없는 경우는?',
     'options': ['간선 가중치가 모두 같을 때', '음수 가중치 간선이 있을 때', '그래프가 방향 그래프일 때', '정점이 1만 개일 때'],
     'answer': 'B', 'explain': '한 번 확정한 거리가 나중에 음수 간선 때문에 더 줄어들 수 있어 그리디 선택이 틀린다.'},
    {'q': '크러스컬 알고리즘에서 Union-Find 를 쓰는 목적은?',
     'options': ['간선을 정렬하기 위해', '간선을 추가했을 때 사이클이 생기는지 빠르게 판단하기 위해',
                 '최단 거리를 구하기 위해', '진입 차수를 세기 위해'], 'answer': 'B',
     'explain': '두 끝 정점의 대표가 같으면 이미 연결되어 있으므로 그 간선을 넣으면 사이클이 생긴다.'},
    {'q': '플로이드-워셜 알고리즘의 세 겹 반복문에서 가장 바깥에 와야 하는 것은?',
     'options': ['출발 정점', '도착 정점', '경유 정점', '순서는 상관없다'], 'answer': 'C',
     'explain': '경유 정점 k 를 하나씩 허용해 가는 동적 계획법이므로 k 가 가장 바깥 반복이어야 한다.'},
]


def gen_dfs_bfs(rng):
    tests = []
    for _ in range(12):
        size = rng.randint(1, 12)
        edges = [[rng.randint(1, size), rng.randint(1, size)] for _ in range(rng.randint(0, 20))]
        tests.append((size, edges, rng.randint(1, size)))
    return tests


def gen_components(rng):
    tests = []
    for _ in range(12):
        size = rng.randint(1, 15)
        edges = []
        for _ in range(rng.randint(0, 15)):
            first, second = rng.sample(range(1, size + 1), 2) if size > 1 else (1, 1)
            if first != second:
                edges.append([first, second])
        tests.append((size, edges))
    size = 100000
    tests.append((size, [[rng.randint(1, size), rng.randint(1, size)] for _ in range(100000)]))
    tests.append((size, [[number, number + 1] for number in range(1, size)]))
    return tests


def gen_maze(rng):
    tests = []
    for _ in range(12):
        rows, cols = rng.randint(2, 8), rng.randint(2, 8)
        grid = [[rng.choice('1110') for _ in range(cols)] for _ in range(rows)]
        grid[0][0] = grid[rows - 1][cols - 1] = '1'
        tests.append((['' .join(row) for row in grid],))
    tests.append((['1' * 100 for _ in range(100)],))
    return tests


def gen_topo(rng):
    tests = []
    for _ in range(12):
        size = rng.randint(1, 12)
        order = list(range(1, size + 1))
        rng.shuffle(order)
        edges = []
        for _ in range(rng.randint(0, 15)):
            if size > 1:
                first, second = sorted(rng.sample(range(size), 2))
                edges.append([order[first], order[second]])
        tests.append((size, edges))
    size = 30000
    order = list(range(1, size + 1))
    rng.shuffle(order)
    edges = []
    for _ in range(100000):
        first, second = sorted(rng.sample(range(size), 2))
        edges.append([order[first], order[second]])
    tests.append((size, edges))
    return tests


def gen_dijkstra(rng):
    tests = []
    for _ in range(12):
        size = rng.randint(1, 10)
        edges = [[rng.randint(1, size), rng.randint(1, size), rng.randint(1, 10)] for _ in range(rng.randint(0, 25))]
        tests.append((size, edges, rng.randint(1, size)))
    size = 20000
    edges = [[rng.randint(1, size), rng.randint(1, size), rng.randint(1, 10)] for _ in range(200000)]
    tests.append((size, edges, 1))
    return tests


def gen_mst(rng):
    tests = []
    for _ in range(12):
        size = rng.randint(2, 12)
        edges = [[number, rng.randint(1, number - 1), rng.randint(-5, 20)] for number in range(2, size + 1)]
        for _ in range(rng.randint(0, 20)):
            first, second = rng.sample(range(1, size + 1), 2)
            edges.append([first, second, rng.randint(-5, 20)])
        rng.shuffle(edges)
        tests.append((size, edges))
    size = 10000
    edges = [[number, rng.randint(1, number - 1), rng.randint(1, 10**6)] for number in range(2, size + 1)]
    edges += [[rng.randint(1, size), rng.randint(1, size), rng.randint(1, 10**6)] for _ in range(90000)]
    tests.append((size, edges))
    return tests


PROBLEMS = [
    {
        'id': 'P8-1', 'level': '하', 'title': 'DFS와 BFS', 'func': 'dfs_bfs', 'seed': 801,
        'statement': """
정점 `size`개(1번부터 `size`번)와 무방향 간선 목록 `edges`가 주어진다(같은 간선이 여러 번 나오거나 자기 자신으로 가는 간선이 있을 수 있다).
`start`에서 DFS와 BFS로 방문한 순서를 `[DFS 순서, BFS 순서]`로 반환하라.
방문할 수 있는 정점이 여러 개이면 **번호가 작은 정점부터** 방문한다.
""",
        'source': '백준 1260 DFS와 BFS',
        'stub': """
from collections import deque

def dfs_bfs(size, edges, start):
    graph = [[] for _ in range(size + 1)]
    # 그래프를 만들고 이웃을 정렬한 뒤 탐색하세요
    pass
""",
        'solution': """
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
""",
        'explanation': """
무방향 그래프이므로 간선마다 양쪽에 추가한다. 이웃을 정렬해 두면 '작은 번호부터' 조건이 자동으로 지켜진다.
BFS에서 '꺼낼 때'가 아니라 '넣을 때' 방문 표시를 해야 같은 정점이 큐에 여러 번 들어가지 않는다. 두 탐색 모두 O(N + M)이다.
""",
        'examples': [((4, [[1, 2], [1, 3], [1, 4], [2, 4], [3, 4]], 1), [[1, 2, 4, 3], [1, 2, 3, 4]]),
                     ((5, [[5, 4], [4, 3], [3, 2], [2, 1]], 3), [[3, 2, 1, 4, 5], [3, 2, 4, 1, 5]])],
        'gen': gen_dfs_bfs,
    },
    {
        'id': 'P8-2', 'level': '중', 'title': '연결 요소의 개수', 'func': 'count_components', 'seed': 802,
        'statement': """
정점 `size`개(1번부터)와 무방향 간선 목록 `edges`가 주어진다. 연결 요소(연결 성분)의 개수를 반환하라.
(정점과 간선 모두 최대 100,000개, 한 줄로 길게 이어진 그래프도 있으므로 재귀 깊이에 주의)
""",
        'source': '백준 11724 연결 요소의 개수',
        'stub': """
def count_components(size, edges):
    # BFS, 반복문 DFS, Union-Find 중 하나로 풀어 보세요
    pass
""",
        'solution': """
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
""",
        'explanation': """
방문하지 않은 정점에서 탐색을 시작할 때마다 연결 요소가 하나 늘어난다. 10만 개 정점이 한 줄로 이어지면
재귀 DFS의 깊이가 10만이 되어 파이썬에서 위험하다. 그래서 BFS(또는 스택을 쓰는 반복 DFS)를 썼다.
크러스컬에서 쓰는 Union-Find로도 풀 수 있다. 합쳐질 때마다 개수를 1씩 줄이면 된다.
""",
        'examples': [((6, [[1, 2], [2, 5], [5, 1], [3, 4], [4, 6]]), 2), ((3, []), 3)],
        'gen': gen_components,
    },
    {
        'id': 'P8-3', 'level': '중', 'title': '미로 탐색', 'func': 'maze_shortest', 'seed': 803,
        'statement': """
'1'은 이동할 수 있는 칸, '0'은 벽인 미로가 문자열 리스트 `maze`로 주어진다. (0, 0)에서 출발해 오른쪽 아래 끝 칸으로 가려 한다.
상하좌우로만 움직일 때 지나야 하는 **칸 수의 최솟값**(출발 칸과 도착 칸 포함)을 반환하라. 도착할 수 없으면 -1을 반환한다.
""",
        'source': '백준 2178 미로 탐색',
        'stub': """
from collections import deque

def maze_shortest(maze):
    # 격자의 각 칸을 정점으로 보고 BFS 를 해 보세요
    pass
""",
        'solution': """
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
""",
        'explanation': """
격자 BFS는 대회에 가장 많이 나오는 그래프 유형이다. 칸이 정점이고 인접한 칸 사이가 간선이다.
BFS는 가까운 칸부터 방문하므로 처음 도착할 때 기록한 값이 최단 거리이다. 방향 벡터 `(1,0), (-1,0), (0,1), (0,-1)`과
경계 검사를 함께 기억해 두자. 시간 복잡도는 칸 수에 비례한다(O(R x C)).
""",
        'examples': [((['101111', '101010', '101011', '111011'],), 15), ((['10', '01'],), -1), ((['11', '11'],), 3)],
        'gen': gen_maze,
    },
    {
        'id': 'P8-4', 'level': '중', 'title': '줄 세우기 (위상 정렬)', 'func': 'topo_order', 'seed': 804,
        'statement': """
학생 `size`명(1번부터)과 키 비교 결과 `edges`가 주어진다. `[a, b]`는 a가 b보다 앞에 서야 한다는 뜻이다(사이클은 없다).
조건을 만족하는 줄 세우기 순서를 반환하라. 답이 여러 가지이면 **앞에 설 수 있는 학생 중 번호가 가장 작은 학생**을 먼저 세운다.
""",
        'source': '백준 2252 줄 세우기 / 1766 문제집',
        'stub': """
import heapq

def topo_order(size, edges):
    # 진입 차수(indegree)를 세고, 0 인 학생들을 우선순위 큐에 넣어 보세요
    pass
""",
        'solution': """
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
""",
        'explanation': """
Kahn 알고리즘에서 큐 대신 최소 힙을 쓰면 '가능한 학생 중 번호가 가장 작은 학생'을 고를 수 있다. O((N + M) log N)이다.
꺼낸 학생 수가 N보다 적으면 사이클이 있다는 뜻이다. 이 성질을 이용해 사이클을 판정할 수도 있다.
""",
        'examples': [((3, [[1, 3], [2, 3]]), [1, 2, 3]), ((4, [[4, 2], [3, 1]]), [3, 1, 4, 2])],
        'gen': gen_topo,
        'time_limit': 5,
    },
    {
        'id': 'P8-5', 'level': '상', 'title': '최단 경로 (다익스트라)', 'func': 'shortest_paths', 'seed': 805,
        'statement': """
정점 `size`개(1번부터)와 방향 간선 `[u, v, w]` 목록 `edges`(u에서 v로 가는 가중치 w >= 1, 같은 두 정점 사이에 여러 간선이 있을 수 있다),
시작 정점 `start`가 주어진다. 각 정점(1번부터 `size`번)까지의 최단 거리를 리스트로 반환하라. 갈 수 없으면 -1이다.
(정점 <= 20,000, 간선 <= 200,000)
""",
        'source': '백준 1753 최단경로',
        'stub': """
import heapq

def shortest_paths(size, edges, start):
    # heapq 를 사용한 다익스트라를 구현하세요
    pass
""",
        'solution': """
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
""",
        'explanation': """
교재 프로그램 8-7은 최솟값 정점을 배열에서 찾아 O(N^2)이다. 정점이 2만 개이면 4억 번의 반복이 필요하다.
heapq를 쓰면 O((N + M) log N)이다. `if cost > dist[vertex]: continue`는 '지연 삭제' 기법이다.
거리가 갱신될 때마다 새 항목을 넣고, 낡은 항목은 꺼낼 때 무시한다. 이 한 줄이 없으면 최악의 경우 매우 느려진다.
""",
        'examples': [((5, [[5, 1, 1], [1, 2, 2], [1, 3, 3], [2, 3, 4], [2, 4, 5], [3, 4, 6]], 1), [0, 2, 3, 7, -1])],
        'gen': gen_dijkstra,
        'time_limit': 5,
    },
    {
        'id': 'P8-6', 'level': '상', 'title': '최소 스패닝 트리', 'func': 'mst_weight', 'seed': 806,
        'statement': """
연결된 무방향 그래프의 정점 수 `size`(1번부터)와 간선 `[a, b, w]` 목록 `edges`가 주어진다(가중치는 음수일 수도 있다).
최소 신장 트리의 가중치 합을 반환하라. 크러스컬 또는 프림 알고리즘을 사용한다.
""",
        'source': '백준 1197 최소 스패닝 트리',
        'stub': """
def mst_weight(size, edges):
    parent = list(range(size + 1))
    # find(경로 압축)와 union 을 만들고 간선을 가중치 순으로 보세요
    pass
""",
        'solution': """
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
""",
        'explanation': """
크러스컬 알고리즘이다. 간선 정렬에 O(M log M)이 들고, 경로 압축을 한 Union-Find는 연산 하나가 거의 상수 시간이다.
find를 재귀로 쓰면 압축 전에 경로가 길 때 재귀 한도에 걸릴 수 있어 반복문으로 썼다.
음수 가중치가 있어도 MST 알고리즘은 그대로 동작한다. 다익스트라와 다른 점이다.
""",
        'examples': [((3, [[1, 2, 1], [2, 3, 2], [1, 3, 3]]), 3),
                     ((7, [[1, 2, 9], [1, 3, 10], [2, 4, 10], [2, 5, 5], [2, 7, 3], [3, 4, 9], [3, 5, 7],
                           [3, 6, 2], [4, 6, 4], [4, 7, 8], [5, 7, 1], [6, 7, 6]]), 25)],
        'gen': gen_mst,
        'time_limit': 5,
    },
]
