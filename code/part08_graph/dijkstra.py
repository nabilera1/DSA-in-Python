"""
[프로그램 8-7] 다익스트라 알고리즘 (Dijkstra, 1956 고안 / 1959 발표) - 단일 출발점 최단 경로

조건: 모든 간선의 가중치가 0 이상이어야 한다. (음수 간선이 있으면 벨만-포드)

방법(그리디)
- dist[v] : 지금까지 알려진 출발점 -> v 최단 거리 (처음에는 출발점 0, 나머지 무한대)
- 아직 확정되지 않은 정점 중 dist 가 가장 작은 정점 u 를 '확정'하고,
  u 의 이웃 w 에 대해 dist[u] + weight < dist[w] 이면 갱신한다(간선 완화, relaxation).

시간 복잡도
- 배열에서 최솟값을 찾으면 O(N^2)                     (원본 방식)
- 우선순위 큐(heapq)를 쓰면 O((N + M) log N)          (대회 표준, 백준 1753 최단경로)

2025년 소식: 방향 그래프의 단일 출발점 최단 경로를 O(M log^(2/3) N) 에 푸는 알고리즘이 발표되어
'정렬 장벽'을 넘었다는 평가를 받았다(Duan 외, STOC 2025 최우수 논문). 다만 대회와 실무에서는
여전히 heapq 다익스트라가 표준이다.

원본 코드와 달라진 점
- 연결되지 않은 정점이 있으면 원본은 m = -1 상태로 visited[-1] 을 바꾸고, 경로를 출력하는 부분에서
  previous 가 None 이라 무한 루프/오류가 날 수 있다. -> 도달 불가 처리를 추가했다.
"""
import heapq

INF = float('inf')

GRAPH = [
    [(1, 1), (3, 2)],
    [(0, 1), (2, 4), (3, 3), (4, 1), (5, 6)],
    [(1, 4), (5, 1), (6, 1), (7, 2)],
    [(0, 2), (1, 3), (4, 5)],
    [(1, 1), (3, 5), (6, 2)],
    [(1, 6), (2, 1), (7, 9)],
    [(2, 1), (4, 2), (7, 1)],
    [(2, 2), (5, 9), (6, 1)],
]


def dijkstra_array(graph: list, source: int):
    """O(N^2) 버전. (dist, previous) 반환"""
    size = len(graph)
    dist = [INF] * size
    previous = [None] * size
    done = [False] * size
    dist[source] = 0
    previous[source] = source
    for _ in range(size):
        current, best = -1, INF
        for vertex in range(size):
            if not done[vertex] and dist[vertex] < best:
                current, best = vertex, dist[vertex]
        if current == -1:
            break                                    # 남은 정점은 모두 도달 불가
        done[current] = True
        for neighbor, weight in graph[current]:
            if not done[neighbor] and dist[current] + weight < dist[neighbor]:
                dist[neighbor] = dist[current] + weight   # 간선 완화
                previous[neighbor] = current
    return dist, previous


def dijkstra_heap(graph: list, source: int) -> list:
    """우선순위 큐 버전. dist 반환"""
    dist = [INF] * len(graph)
    dist[source] = 0
    heap = [(0, source)]
    while heap:
        cost, vertex = heapq.heappop(heap)
        if cost > dist[vertex]:
            continue                                 # 이미 더 짧은 거리로 처리된 낡은 항목
        for neighbor, weight in graph[vertex]:
            new_cost = cost + weight
            if new_cost < dist[neighbor]:
                dist[neighbor] = new_cost
                heapq.heappush(heap, (new_cost, neighbor))
    return dist


def build_path(previous: list, source: int, target: int) -> list:
    """previous 를 거꾸로 따라가 source -> target 경로를 만든다. 도달 불가면 빈 리스트"""
    if previous[target] is None:
        return []
    path = [target]
    while path[-1] != source:
        path.append(previous[path[-1]])
    return path[::-1]


if __name__ == "__main__":
    source = 0
    dist, previous = dijkstra_array(GRAPH, source)
    print(f'정점 {source}(으)로부터 최단 거리:')
    for vertex, distance in enumerate(dist):
        print(f'[{source}, {vertex}] =', distance if distance != INF else '경로 없음')
    print(f'\n정점 {source}(으)로부터의 최단 경로')
    for vertex in range(len(GRAPH)):
        print(' -> '.join(map(str, build_path(previous, source, vertex))))
    assert dist == dijkstra_heap(GRAPH, source)
