"""
[프로그램 1-5] 섬 관광 - 순환(재귀)으로 이진 트리 돌아보기

학습 목표
- 순환(recursion): 함수가 자기 자신을 다시 호출하는 것.
  반드시 '멈추는 조건(기저 사례, base case)'이 있어야 한다. 여기서는 island is None.
- 세 가지 관광 코스는 Part 4에서 배울 '전위/중위/후위 순회'와 정확히 같다.
    A-코스: 방문 -> 왼쪽 -> 오른쪽  (전위 순회, preorder)
    B-코스: 왼쪽 -> 방문 -> 오른쪽  (중위 순회, inorder)
    C-코스: 왼쪽 -> 오른쪽 -> 방문  (후위 순회, postorder)

원본 코드와 달라진 점
- 원본의 함수 이름 map() 은 파이썬 내장 함수 map 을 가려 버리므로 build_map() 으로 바꾸었다.
- 방문 순서를 print 대신 리스트로 모아 반환하게 하여 테스트하기 쉽게 하였다.
"""


class Island:
    """섬 하나. 왼쪽 다리(left)와 오른쪽 다리(right)로 다른 섬과 연결된다."""

    def __init__(self, name, left=None, right=None):
        self.name = name
        self.left = left
        self.right = right


def build_map() -> Island:
    """관광 지도를 만들고 출발 섬(H)을 반환한다.

                 H
               /   \\
              F     S
             / \\   / \\
            U   E Z   K
           /   /       \\
          N   A         Y
               \\
                T
    """
    islands = {name: Island(name) for name in "HFSUEZKNAYT"}
    islands['H'].left, islands['H'].right = islands['F'], islands['S']
    islands['F'].left, islands['F'].right = islands['U'], islands['E']
    islands['S'].left, islands['S'].right = islands['Z'], islands['K']
    islands['U'].left = islands['N']
    islands['E'].left = islands['A']
    islands['K'].right = islands['Y']
    islands['A'].right = islands['T']
    return islands['H']


def course_a(island, route):
    """A-코스(전위): 섬을 먼저 방문하고 왼쪽, 오른쪽 순으로 진행"""
    if island is None:          # 기저 사례: 더 갈 섬이 없으면 되돌아간다
        return route
    route.append(island.name)   # 1) 현재 섬 방문
    course_a(island.left, route)    # 2) 왼쪽으로
    course_a(island.right, route)   # 3) 오른쪽으로
    return route


def course_b(island, route):
    """B-코스(중위): 왼쪽을 모두 돌아본 뒤 현재 섬을 방문하고 오른쪽으로"""
    if island is None:
        return route
    course_b(island.left, route)
    route.append(island.name)
    course_b(island.right, route)
    return route


def course_c(island, route):
    """C-코스(후위): 왼쪽, 오른쪽을 모두 돌아본 뒤 마지막에 현재 섬을 방문"""
    if island is None:
        return route
    course_c(island.left, route)
    course_c(island.right, route)
    route.append(island.name)
    return route


if __name__ == "__main__":
    start = build_map()
    print('A-코스:\t', ' -> '.join(course_a(start, [])))
    print('B-코스:\t', ' -> '.join(course_b(start, [])))
    print('C-코스:\t', ' -> '.join(course_c(start, [])))
