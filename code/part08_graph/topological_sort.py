"""
[프로그램 8-4] 위상 정렬 (Topological Sort)

방향 그래프에 사이클이 없을 때(DAG), 모든 간선 u -> v 에 대해 u 가 v 보다 앞에 오도록 정점을 나열한다.
예) 선수 과목 순서, 빌드 순서, 작업 일정. 답이 여러 개일 수 있다.

방법 1 (교재): DFS 가 끝나는 순서(후위)로 정점을 모은 뒤 뒤집는다.      O(N + M)
방법 2 (Kahn 알고리즘): 진입 차수가 0 인 정점을 큐로 하나씩 꺼낸다.   O(N + M)
  - 대회에서 더 자주 쓰인다. 꺼낸 정점 수가 N 보다 적으면 사이클이 있다는 뜻이다.
  - 대표 문제: 백준 2252 줄 세우기, 1766 문제집(우선순위 큐 사용), 1005 ACM Craft

원본 코드와 달라진 점
- 원본 파일 맨 앞에 보이지 않는 BOM 문자(U+FEFF)가 있어 일부 환경에서 오류가 날 수 있었다. 제거함.
- 원본 주석 'i에서 진출하는 간선이 더 이상 없으므로 i를 s에 추가' 는 v 의 오타이다.
"""
from collections import deque

ADJACENCY = [[1], [3, 4], [0, 1], [6], [5], [3, 7], [7], [8], []]


def topological_sort_dfs(graph: list) -> list:
    visited = [False] * len(graph)
    finished = []

    def dfs(vertex: int):
        visited[vertex] = True
        for neighbor in graph[vertex]:
            if not visited[neighbor]:
                dfs(neighbor)
        finished.append(vertex)         # vertex 에서 더 갈 곳이 없을 때 추가

    for start in range(len(graph)):
        if not visited[start]:
            dfs(start)
    finished.reverse()
    return finished


def topological_sort_kahn(graph: list):
    """위상 순서 리스트를 반환한다. 사이클이 있으면 None."""
    indegree = [0] * len(graph)
    for vertex in range(len(graph)):
        for neighbor in graph[vertex]:
            indegree[neighbor] += 1
    queue = deque(vertex for vertex in range(len(graph)) if indegree[vertex] == 0)
    order = []
    while queue:
        vertex = queue.popleft()
        order.append(vertex)
        for neighbor in graph[vertex]:
            indegree[neighbor] -= 1
            if indegree[neighbor] == 0:
                queue.append(neighbor)
    return order if len(order) == len(graph) else None


if __name__ == "__main__":
    print('위상 정렬(DFS):', topological_sort_dfs(ADJACENCY))
    # 주의: 이 예제 그래프에는 0 -> 1, 2 -> 0, 2 -> 1 간선이 있고 사이클은 없다.
    print('위상 정렬(Kahn):', topological_sort_kahn(ADJACENCY))
