"""
[프로그램 8-6] 프림 알고리즘 (Prim, 1957 / Jarnik, 1930) - 최소 신장 트리

방법(그리디): 트리에 정점 하나로 시작해서, '트리와 트리 밖을 잇는 간선' 중 가장 가벼운 것을
              골라 그 끝 정점을 트리에 넣는 일을 반복한다.
- D[v] : 트리에서 v 로 가는 가장 가벼운 간선의 가중치
- 배열로 최솟값을 찾으면 O(N^2)  (원본 방식, 간선이 아주 많은 밀집 그래프에 적합)
- 우선순위 큐(heapq)를 쓰면 O(M log N)  (대회에서 주로 쓰는 방식)

원본 코드와 달라진 점
- 그래프가 연결되어 있지 않으면 원본은 m = -1 인 상태로 visited[-1] 을 건드리는 오류가 있다.
  -> 더 이상 도달할 정점이 없으면 멈춘다.
- sys.maxsize 대신 float('inf') 를 '무한대'로 사용하였다.
"""
import heapq

INF = float('inf')

GRAPH = [
    [(1, 9), (2, 10)],
    [(0, 9), (3, 10), (4, 5), (6, 3)],
    [(0, 10), (3, 9), (4, 7), (5, 2)],
    [(1, 10), (2, 9), (5, 4), (6, 8)],
    [(1, 5), (2, 7), (6, 1)],
    [(2, 2), (3, 4), (6, 6)],
    [(1, 3), (3, 8), (4, 1), (5, 6)],
]


def prim_array(graph: list, start: int = 0):
    """O(N^2) 버전. (트리 간선 리스트 [(v, previous[v])...], 총 가중치) 반환"""
    size = len(graph)
    in_tree = [False] * size
    dist = [INF] * size
    previous = [None] * size
    dist[start] = 0
    for _ in range(size):
        current, best = -1, INF
        for vertex in range(size):                 # 트리 밖에서 D 가 가장 작은 정점
            if not in_tree[vertex] and dist[vertex] < best:
                current, best = vertex, dist[vertex]
        if current == -1:
            break                                  # 연결되지 않은 그래프
        in_tree[current] = True
        for neighbor, weight in graph[current]:
            if not in_tree[neighbor] and weight < dist[neighbor]:
                dist[neighbor] = weight
                previous[neighbor] = current
    edges = [(vertex, previous[vertex]) for vertex in range(size) if previous[vertex] is not None]
    return edges, sum(dist[vertex] for vertex in range(size) if in_tree[vertex])


def prim_heap(graph: list, start: int = 0) -> int:
    """우선순위 큐 버전. 총 가중치만 반환."""
    in_tree = [False] * len(graph)
    heap = [(0, start)]
    total = 0
    while heap:
        weight, vertex = heapq.heappop(heap)
        if in_tree[vertex]:
            continue                                 # 이미 더 싼 간선으로 들어온 정점
        in_tree[vertex] = True
        total += weight
        for neighbor, edge_weight in graph[vertex]:
            if not in_tree[neighbor]:
                heapq.heappush(heap, (edge_weight, neighbor))
    return total


if __name__ == "__main__":
    tree, cost = prim_array(GRAPH)
    print('최소 신장 트리:', tree)
    print('최소 신장 트리 가중치:', cost)          # 25
    print('우선순위 큐 버전:', prim_heap(GRAPH))
