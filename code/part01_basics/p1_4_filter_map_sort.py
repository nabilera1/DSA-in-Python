"""
[프로그램 1-4] lambda, filter, map, 그리고 key 를 이용한 정렬

학습 목표
- lambda 는 이름 없는 한 줄짜리 함수이다.
- filter(조건함수, 반복가능객체) : 조건이 참인 원소만 남긴다.
- map(변환함수, 반복가능객체)    : 모든 원소를 변환한다.
- list.sort(key=함수)           : 각 원소에 함수를 적용한 값을 기준으로 정렬한다.
  그래프 알고리즘(크러스컬)에서 간선을 가중치 순으로 정렬할 때 그대로 쓰인다.
"""

if __name__ == "__main__":
    numbers = [1, 5, 4, 6, 8, 11, 3, 12]

    evens = list(filter(lambda value: value % 2 == 0, numbers))
    print(evens)            # [4, 6, 8, 12]

    ten_times = list(map(lambda value: value * 10, numbers))
    print(ten_times)        # [10, 50, 40, 60, 80, 110, 30, 120]

    # 같은 결과를 '리스트 컴프리헨션'으로도 쓸 수 있다. (대회에서는 이 방식을 더 자주 쓴다)
    assert evens == [value for value in numbers if value % 2 == 0]
    assert ten_times == [value * 10 for value in numbers]

    # [시작정점, 끝정점, 가중치] 형태의 간선 목록을 가중치(인덱스 2) 기준으로 정렬
    edges = [[0, 1, 8], [7, 2, 2], [5, 3, 10], [1, 4, 5]]
    edges.sort(key=lambda edge: edge[2])
    print(edges)            # [[7, 2, 2], [1, 4, 5], [0, 1, 8], [5, 3, 10]]
