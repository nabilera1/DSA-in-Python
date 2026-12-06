"""
[프로그램 5-3, 5-4] AVL 트리 - 스스로 균형을 잡는 이진 탐색 트리

균형 인수(balance factor) bf = (왼쪽 서브트리 높이) - (오른쪽 서브트리 높이)
AVL 조건: 모든 노드에서 bf 가 -1, 0, 1 중 하나 -> 높이가 항상 O(log N)

삽입/삭제 후 bf 가 2 또는 -2 가 된 노드에서 회전으로 균형을 되찾는다.
  경우   조건                          처리
  LL     bf(n) > 1,  bf(n.left) >= 0    오른쪽 회전 1번
  LR     bf(n) > 1,  bf(n.left) < 0     왼쪽 자식을 왼쪽 회전 -> n 을 오른쪽 회전
  RR     bf(n) < -1, bf(n.right) <= 0   왼쪽 회전 1번
  RL     bf(n) < -1, bf(n.right) > 0    오른쪽 자식을 오른쪽 회전 -> n 을 왼쪽 회전

오른쪽 회전(rotate_right) 그림
        n                 x
       / \\               / \\
      x   C     ==>      A   n
     / \\                    / \\
    A   B                  B   C

원본 코드의 문제점과 수정 내용
1) preorder/inorder 가 빈 트리(root 가 None)에서 호출되면 None.key 에 접근해 오류가 난다. -> None 검사.
2) delete_min 이 빈 트리일 때 메시지 출력 후 계속 진행해 오류가 난다. -> return 추가.
3) 회전 후 높이 갱신 순서(아래로 내려간 n 먼저, 새 루트 x 나중)는 원본이 올바르며 그대로 유지했다.
"""


class Node:
    def __init__(self, key, value, height, left=None, right=None):
        self.key = key
        self.value = value
        self.height = height
        self.left = left
        self.right = right


class AVL:
    def __init__(self):
        self.root = None

    def height(self, node) -> int:
        return 0 if node is None else node.height

    def _update_height(self, node):
        node.height = max(self.height(node.left), self.height(node.right)) + 1

    def bf(self, node) -> int:
        return self.height(node.left) - self.height(node.right)

    # ---------- 회전 ----------
    def rotate_right(self, node):
        pivot = node.left
        node.left = pivot.right
        pivot.right = node
        self._update_height(node)       # 아래로 내려간 노드부터 갱신
        self._update_height(pivot)
        return pivot                    # 새 서브트리의 루트

    def rotate_left(self, node):
        pivot = node.right
        node.right = pivot.left
        pivot.left = node
        self._update_height(node)
        self._update_height(pivot)
        return pivot

    def balance(self, node):
        if self.bf(node) > 1:                       # 왼쪽이 너무 높음
            if self.bf(node.left) < 0:              # LR 경우
                node.left = self.rotate_left(node.left)
            node = self.rotate_right(node)          # LL 경우 (LR 도 여기로 마무리)
        elif self.bf(node) < -1:                    # 오른쪽이 너무 높음
            if self.bf(node.right) > 0:             # RL 경우
                node.right = self.rotate_right(node.right)
            node = self.rotate_left(node)           # RR 경우
        return node

    # ---------- 삽입 ----------
    def put(self, key, value):
        self.root = self._put(self.root, key, value)

    def _put(self, node, key, value):
        if node is None:
            return Node(key, value, 1)
        if key < node.key:
            node.left = self._put(node.left, key, value)
        elif key > node.key:
            node.right = self._put(node.right, key, value)
        else:
            node.value = value
            return node
        self._update_height(node)
        return self.balance(node)                   # 돌아오는 길에 균형 검사

    # ---------- 탐색 ----------
    def get(self, key):
        node = self.root
        while node is not None:
            if key < node.key:
                node = node.left
            elif key > node.key:
                node = node.right
            else:
                return node.value
        return None

    # ---------- 삭제 ----------
    def _minimum(self, node):
        while node.left is not None:
            node = node.left
        return node

    def delete_min(self):
        if self.root is None:
            return
        self.root = self._del_min(self.root)

    def _del_min(self, node):
        if node.left is None:
            return node.right
        node.left = self._del_min(node.left)
        self._update_height(node)
        return self.balance(node)

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None
        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.right is None:
                return node.left
            if node.left is None:
                return node.right
            target = node
            node = self._minimum(target.right)
            node.right = self._del_min(target.right)
            node.left = target.left
        self._update_height(node)
        return self.balance(node)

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


if __name__ == "__main__":
    tree = AVL()
    for key, fruit in [(75, 'apple'), (80, 'grape'), (85, 'lime'), (20, 'mango'),
                       (10, 'strawberry'), (50, 'banana'), (30, 'cherry'),
                       (40, 'watermelon'), (70, 'melon'), (90, 'plum')]:
        tree.put(key, fruit)
    print('전위 순회:\t', *tree.preorder(tree.root))
    print('중위 순회:\t', *tree.inorder(tree.root))
    print('75와 85 삭제 후:')
    tree.delete(75)
    tree.delete(85)
    print('전위 순회:\t', *tree.preorder(tree.root))
    print('중위 순회:\t', *tree.inorder(tree.root))
