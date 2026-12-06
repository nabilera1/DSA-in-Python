"""
[프로그램 8-1] 깊이 우선 탐색 (DFS, Depth-First Search)

방법: 한 방향으로 갈 수 있는 데까지 깊이 들어갔다가, 막히면 되돌아와(backtrack) 다른 길로 간다.
      순환(재귀) 또는 스택으로 구현한다.

- 인접 리스트로 표현하면 O(N + M)  (N: 정점 수, M: 간선 수)
- 응용: 연결 성분, 위상 정렬, 사이클 찾기, 미로 탐색, 백트래킹

예제 그래프 (무방향, adjacency 의 각 리스트 순서대로 방문한다)
    0: [2, 1]   1: [3, 0]   2: [3, 0]   3: [9, 8, 2, 1]
    4: [5]      5: [7, 6, 4]   6: [7, 5]   7: [6, 5]   8: [3]   9: [3]
    -> 0~3, 8, 9 이 하나의 덩어리, 4~7 이 또 하나의 덩어리

대회 팁
- 파이썬 재귀 한도(기본 1000)를 넘는 깊이가 나올 수 있으면
  sys.setrecursionlimit 를 늘리거나 아래 dfs_iterative 처럼 스택으로 구현한다.
"""
import sys

ADJACENCY = [[2, 1], [3, 0], [3, 0], [9, 8, 2, 1],
             [5], [7, 6, 4], [7, 5], [6, 5], [3], [3]]


def dfs(graph: list, vertex: int, visited: list, order: list):
    visited[vertex] = True
    order.append(vertex)                       # 정점 방문
    for neighbor in graph[vertex]:
        if not visited[neighbor]:
            dfs(graph, neighbor, visited, order)


def dfs_all(graph: list) -> list:
    """모든 정점을 방문한다(그래프가 여러 덩어리여도)."""
    visited = [False] * len(graph)
    order = []
    for start in range(len(graph)):
        if not visited[start]:
            dfs(graph, start, visited, order)
    return order


def dfs_iterative(graph: list, start: int) -> list:
    """스택을 사용한 DFS. 재귀 버전과 같은 순서를 얻기 위해 이웃을 거꾸로 넣는다."""
    visited = [False] * len(graph)
    order, stack = [], [start]
    while stack:
        vertex = stack.pop()
        if visited[vertex]:
            continue
        visited[vertex] = True
        order.append(vertex)
        for neighbor in reversed(graph[vertex]):
            if not visited[neighbor]:
                stack.append(neighbor)
    return order


if __name__ == "__main__":
    sys.setrecursionlimit(10**6)
    print('DFS 방문 순서:', *dfs_all(ADJACENCY))      # 0 2 3 9 8 1 4 5 7 6
    print('반복 DFS(0부터):', *dfs_iterative(ADJACENCY, 0))
