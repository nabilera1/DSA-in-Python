"""
[프로그램 8-3] 연결 성분 (Connected Components)

무방향 그래프에서 서로 오갈 수 있는 정점들의 최대 묶음을 연결 성분이라 한다.
방법: 방문하지 않은 정점에서 DFS(또는 BFS)를 한 번 시작할 때마다 성분이 하나 생긴다.  O(N + M)
대표 문제: 백준 11724 연결 요소의 개수, 2667 단지번호붙이기(격자 버전)

원본 코드와 달라진 점
- 원본은 dfs 안에서 '전역 변수' cc 에 append 했다. for 문에서 cc = [] 로 새 리스트를 만들면
  dfs 가 그 전역 이름을 보게 되어 동작은 하지만, 함수만 떼어 쓰면 깨진다. -> 매개변수로 전달.
"""

ADJACENCY = [[3], [6, 10], [7, 11], [0, 6, 8], [13], [14],
             [1, 3, 8, 10, 11], [2, 11], [3, 6, 10, 12],
             [13], [1, 6, 8], [2, 6, 7], [8], [4, 9], [5]]


def connected_components(graph: list) -> list:
    visited = [False] * len(graph)
    components = []

    def dfs(vertex: int, component: list):
        visited[vertex] = True
        component.append(vertex)
        for neighbor in graph[vertex]:
            if not visited[neighbor]:
                dfs(neighbor, component)

    for start in range(len(graph)):
        if not visited[start]:
            component = []
            dfs(start, component)
            components.append(component)
    return components


if __name__ == "__main__":
    print('연결 성분 리스트:')
    print(connected_components(ADJACENCY))
