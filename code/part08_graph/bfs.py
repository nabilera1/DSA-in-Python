"""
[프로그램 8-2] 너비 우선 탐색 (BFS, Breadth-First Search)

방법: 시작 정점에서 가까운 정점부터(거리 1, 2, 3, ... 순서로) 방문한다. 큐를 사용한다.
- O(N + M)
- 가중치가 없는 그래프에서 '최단 거리(간선 수)'를 구하는 기본 도구
  (백준 2178 미로 탐색, 7576 토마토, 1697 숨바꼭질 - 대회 최빈출 유형)

중요: 정점을 큐에 '넣을 때' 방문 표시를 해야 같은 정점이 큐에 여러 번 들어가지 않는다.

원본 코드와 달라진 점
- list.pop(0) (O(N)) 대신 deque.popleft() (O(1)) 사용
- 거리 배열을 함께 계산하는 bfs_distance, 격자 미로 최단 거리 maze_shortest 를 추가
"""
from collections import deque

ADJACENCY = [[2, 1], [3, 0], [3, 0], [9, 8, 2, 1],
             [5], [7, 6, 4], [7, 5], [6, 5], [3], [3]]


def bfs(graph: list, start: int, visited: list, order: list):
    queue = deque([start])
    visited[start] = True
    while queue:
        vertex = queue.popleft()
        order.append(vertex)
        for neighbor in graph[vertex]:
            if not visited[neighbor]:
                visited[neighbor] = True          # 넣을 때 표시
                queue.append(neighbor)


def bfs_all(graph: list) -> list:
    visited = [False] * len(graph)
    order = []
    for start in range(len(graph)):
        if not visited[start]:
            bfs(graph, start, visited, order)
    return order


def bfs_distance(graph: list, start: int) -> list:
    """start 에서 각 정점까지의 최소 간선 수. 갈 수 없으면 -1"""
    distance = [-1] * len(graph)
    distance[start] = 0
    queue = deque([start])
    while queue:
        vertex = queue.popleft()
        for neighbor in graph[vertex]:
            if distance[neighbor] == -1:
                distance[neighbor] = distance[vertex] + 1
                queue.append(neighbor)
    return distance


def maze_shortest(maze: list) -> int:
    """'1' 은 길, '0' 은 벽. (0,0)에서 (R-1,C-1)까지 지나는 칸 수의 최솟값 (시작, 끝 칸 포함).
    도달할 수 없으면 -1. (백준 2178 유형)"""
    rows, cols = len(maze), len(maze[0])
    if maze[0][0] != '1':
        return -1
    steps = [[0] * cols for _ in range(rows)]
    steps[0][0] = 1
    queue = deque([(0, 0)])
    while queue:
        row, col = queue.popleft()
        for d_row, d_col in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            next_row, next_col = row + d_row, col + d_col
            if 0 <= next_row < rows and 0 <= next_col < cols \
                    and maze[next_row][next_col] == '1' and steps[next_row][next_col] == 0:
                steps[next_row][next_col] = steps[row][col] + 1
                queue.append((next_row, next_col))
    return steps[rows - 1][cols - 1] or -1


if __name__ == "__main__":
    print('BFS 방문 순서:', *bfs_all(ADJACENCY))        # 0 2 1 3 9 8 4 5 7 6
    print('0에서의 거리:', bfs_distance(ADJACENCY, 0))
    print(maze_shortest(['101111', '101010', '101011', '111011']))   # 15
