"""
[프로그램 8-5] 크러스컬 알고리즘 (Kruskal, 1956) - 최소 신장 트리(MST)

최소 신장 트리: 모든 정점을 연결하는 간선 부분집합 중 가중치 합이 최소인 트리 (간선 N-1 개)

방법(그리디): 간선을 가중치가 작은 순으로 보면서, 사이클을 만들지 않으면 트리에 넣는다.
사이클 판정: Union-Find (서로소 집합) - 두 정점의 대표(루트)가 같으면 이미 연결되어 있다.
- 간선 정렬 O(M log M) 이 전체 시간을 결정한다.
- Union-Find 에 경로 압축 + 랭크(또는 크기) 합치기를 쓰면 연산 하나가 사실상 상수 시간이다.
대표 문제: 백준 1197 최소 스패닝 트리, 1717 집합의 표현(Union-Find)

원본 코드와 달라진 점
- 원본은 weights.pop(0) 으로 간선을 하나씩 꺼냈다. pop(0) 은 O(M) 이므로 전체가 O(M^2) 이 된다.
  -> 정렬된 리스트를 for 문으로 차례대로 보는 방식으로 바꾸었다.
- 그래프가 연결되어 있지 않으면 원본은 빈 리스트에서 pop 하다가 오류가 난다. -> 안전하게 끝냄.
- 전역 변수 p 를 UnionFind 클래스로 묶고, 랭크 기준 합치기를 추가했다.
"""

EDGES = [(0, 1, 9), (0, 2, 10), (1, 3, 10), (1, 4, 5),
         (1, 6, 3), (2, 3, 9), (2, 4, 7), (2, 5, 2),
         (3, 5, 4), (3, 6, 8), (4, 6, 1), (5, 6, 6)]


class UnionFind:
    def __init__(self, size: int):
        self.parent = list(range(size))   # 처음에는 각자가 자기 집합의 대표
        self.rank = [0] * size

    def find(self, vertex: int) -> int:
        if self.parent[vertex] != vertex:
            self.parent[vertex] = self.find(self.parent[vertex])   # 경로 압축
        return self.parent[vertex]

    def union(self, first: int, second: int) -> bool:
        """두 집합을 합친다. 이미 같은 집합이면 False"""
        root_a, root_b = self.find(first), self.find(second)
        if root_a == root_b:
            return False
        if self.rank[root_a] < self.rank[root_b]:                  # 낮은 트리를 높은 트리 밑에
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        if self.rank[root_a] == self.rank[root_b]:
            self.rank[root_a] += 1
        return True


def kruskal(vertex_count: int, edges: list):
    """(트리 간선 리스트, 총 가중치) 반환. 연결 그래프가 아니면 간선 수가 N-1 보다 적다."""
    union_find = UnionFind(vertex_count)
    tree_edges, total = [], 0
    for start, end, weight in sorted(edges, key=lambda edge: edge[2]):
        if union_find.union(start, end):          # 사이클을 만들지 않으면 채택
            tree_edges.append((start, end))
            total += weight
            if len(tree_edges) == vertex_count - 1:
                break
    return tree_edges, total


if __name__ == "__main__":
    tree, cost = kruskal(7, EDGES)
    print('최소 신장 트리:', tree)
    print('최소 신장 트리 가중치:', cost)          # 25
