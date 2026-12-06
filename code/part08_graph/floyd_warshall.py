"""
[프로그램 8-8] 플로이드-워셜 알고리즘 (Floyd-Warshall) - 모든 쌍 최단 경로

방법(동적 계획법)
- D[i][j] : i 에서 j 로 가는 최단 거리
- 경유 정점 via 를 0 번부터 하나씩 허용하면서
      D[i][j] = min(D[i][j], D[i][via] + D[via][j])
- 세 겹 반복문의 순서가 중요하다: 경유 정점 via 가 '가장 바깥' 반복이어야 한다.
- O(N^3). N 이 수백 이하일 때 사용 (백준 11404 플로이드)
- 음수 간선은 허용하지만 음수 사이클은 안 된다. 실행 후 D[i][i] < 0 이면 음수 사이클이 있다.

원본 코드와 달라진 점
- 원본은 무한대로 sys.maxsize 를 썼다. 파이썬 정수는 넘치지 않지만 'maxsize + (-3)' 처럼
  무한대에 음수를 더하면 무한대보다 작은 값이 되어, 갈 수 없는 경로가 갈 수 있는 것처럼
  계산될 위험이 있다. -> float('inf') 를 쓰고, 무한대끼리 더하지 않도록 검사한다.
"""

INF = float('inf')

DIST = [[0, 4, 2, 5, INF],
        [INF, 0, 1, INF, 4],
        [1, 3, 0, 1, 2],
        [-2, INF, INF, 0, 2],
        [INF, -3, 3, 1, 0]]


def floyd_warshall(matrix: list) -> list:
    size = len(matrix)
    dist = [row[:] for row in matrix]          # 입력을 보존하기 위해 복사
    for via in range(size):                    # 경유 정점이 가장 바깥!
        for src in range(size):
            if dist[src][via] == INF:
                continue
            for dst in range(size):
                if dist[via][dst] == INF:
                    continue
                if dist[src][via] + dist[via][dst] < dist[src][dst]:
                    dist[src][dst] = dist[src][via] + dist[via][dst]
    return dist


def has_negative_cycle(dist: list) -> bool:
    return any(dist[vertex][vertex] < 0 for vertex in range(len(dist)))


if __name__ == "__main__":
    result = floyd_warshall(DIST)
    for row in result:
        print(''.join('%4s' % ('INF' if value == INF else value) for value in row))
    print('음수 사이클:', has_negative_cycle(result))
