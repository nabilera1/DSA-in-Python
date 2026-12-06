"""
[프로그램 5-1, 5-2] 이진 탐색 트리 (Binary Search Tree, BST)

BST 속성: 모든 노드에 대해
    (왼쪽 서브트리의 모든 키) < (노드의 키) < (오른쪽 서브트리의 모든 키)
-> 중위 순회하면 키가 오름차순으로 나온다.

연산 시간 = 트리의 높이 h 에 비례
- 균형이 잘 잡히면 h = O(log N), 정렬된 순서로 넣으면 한쪽으로 치우쳐 h = O(N) (최악)
- 이 최악을 막기 위한 것이 다음 시간의 AVL 트리이다.

삭제의 세 가지 경우
- 자식 0개 : 그냥 삭제 (부모가 None 을 가리키게)
- 자식 1개 : 자식이 내 자리를 대신한다
- 자식 2개 : '중위 후속자'(오른쪽 서브트리의 최솟값)를 내 자리로 옮긴다

원본 코드의 문제점과 수정 내용
1) put_item 에서 키가 이미 있을 때 n.vlaue = value 로 오타가 있어 값이 갱신되지 않았다.
   (vlaue 라는 새 속성이 만들어질 뿐 오류도 나지 않아 찾기 어려운 버그) -> n.value 로 수정.
2) delete_min 에서 빈 트리면 메시지를 출력한 뒤에도 del_min(None) 을 호출해 오류가 났다. -> return 추가.
3) 순회 결과를 리스트로 반환하게 하였다.
"""
from collections import deque


class Node:
    def __init__(self, key, value, left=None, right=None):
        self.key = key
        self.value = value
        self.left = left
        self.right = right


class BST:
    def __init__(self):
        self.root = None

    # ---------- 탐색 ----------
    def get(self, key):
        return self._get(self.root, key)

    def _get(self, node, key):
        if node is None:
            return None                         # 찾는 키가 없음
        if key < node.key:
            return self._get(node.left, key)    # 작으면 왼쪽
        if key > node.key:
            return self._get(node.right, key)   # 크면 오른쪽
        return node.value                       # 같으면 발견

    # ---------- 삽입 ----------
    def put(self, key, value):
        self.root = self._put(self.root, key, value)

    def _put(self, node, key, value):
        """node 를 루트로 하는 서브트리에 (key, value) 를 넣고, 바뀐 서브트리의 루트를 반환한다."""
        if node is None:
            return Node(key, value)
        if key < node.key:
            node.left = self._put(node.left, key, value)
        elif key > node.key:
            node.right = self._put(node.right, key, value)
        else:
            node.value = value                  # 이미 있는 키면 값만 갱신 (원본 오타 수정)
        return node

    # ---------- 최솟값 ----------
    def min(self):
        return None if self.root is None else self._minimum(self.root)

    def _minimum(self, node):
        while node.left is not None:            # 왼쪽 끝까지 내려가면 최솟값
            node = node.left
        return node

    def delete_min(self):
        if self.root is None:
            return                              # 빈 트리면 아무것도 하지 않음
        self.root = self._del_min(self.root)

    def _del_min(self, node):
        if node.left is None:
            return node.right                   # 최솟값 노드를 오른쪽 자식으로 대체
        node.left = self._del_min(node.left)
        return node

    # ---------- 삭제 ----------
    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:                                   # 삭제할 노드 발견
            if node.right is None:              # 자식 0개 또는 왼쪽 자식만
                return node.left
            if node.left is None:               # 오른쪽 자식만
                return node.right
            target = node                       # 자식 2개
            node = self._minimum(target.right)  # 중위 후속자
            node.right = self._del_min(target.right)
            node.left = target.left
        return node

    # ---------- 순회 ----------
    def preorder(self, node, visited=None) -> list:
        visited = [] if visited is None else visited
        if node is not None:
            visited.append(node.key)
            self.preorder(node.left, visited)
            self.preorder(node.right, visited)
        return visited

    def inorder(self, node, visited=None) -> list:
        visited = [] if visited is None else visited
        if node is not None:
            self.inorder(node.left, visited)
            visited.append(node.key)
            self.inorder(node.right, visited)
        return visited

    def levelorder(self) -> list:
        visited, queue = [], deque([self.root] if self.root else [])
        while queue:
            node = queue.popleft()
            visited.append(node.key)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return visited

    def height(self, node) -> int:
        if node is None:
            return 0
        return 1 + max(self.height(node.left), self.height(node.right))


if __name__ == "__main__":
    tree = BST()
    for key, fruit in [(500, 'apple'), (600, 'banana'), (200, 'melon'), (100, 'orange'),
                       (400, 'lime'), (250, 'kiwi'), (150, 'grape'), (800, 'peach'),
                       (700, 'cherry'), (50, 'pear'), (350, 'lemon'), (10, 'plum')]:
        tree.put(key, fruit)
    print('전위 순회:\t', *tree.preorder(tree.root))
    print('중위 순회:\t', *tree.inorder(tree.root))
    print('250:', tree.get(250))
    tree.delete(200)
    print('200 삭제 후:')
    print('전위 순회:\t', *tree.preorder(tree.root))
    print('중위 순회:\t', *tree.inorder(tree.root))
