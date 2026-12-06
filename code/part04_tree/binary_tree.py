"""
[프로그램 4-1, 4-2] 이진 트리와 네 가지 순회, 높이 계산

이진 트리: 각 노드의 자식이 최대 2개(left, right)인 트리

              100
            /     \\
          200      300
         /   \\    /   \\
       400  500  600  700
       /
     800

순회(traversal) - 모든 노드를 한 번씩 방문하는 방법
- 전위(preorder)  : 노드 -> 왼쪽 -> 오른쪽     100 200 400 800 500 300 600 700
- 중위(inorder)   : 왼쪽 -> 노드 -> 오른쪽     800 400 200 500 100 600 300 700
- 후위(postorder) : 왼쪽 -> 오른쪽 -> 노드     800 400 500 200 600 700 300 100
- 레벨(levelorder): 위층부터 왼쪽에서 오른쪽으로 (큐 사용)  100 200 300 400 500 600 700 800
모든 순회는 O(N) 이다.

원본 코드의 문제점과 수정 내용
1) 생성자에서 self._root 를 만들었지만 실제로는 t.root 라는 다른 속성에 루트를 저장했다.
   동작은 하지만 _root 는 끝까지 None 으로 남아 혼동을 준다. -> root 하나로 통일.
2) 레벨 순회에서 list.pop(0) (O(N)) 대신 deque.popleft() (O(1)) 를 사용한다.
3) 빈 트리(root 가 None)에서 레벨 순회를 하면 원본은 None.item 에 접근하여 오류가 난다. -> 처리함.
4) 순회 결과를 리스트로 반환하여 출력 형식과 알고리즘을 분리하였다.
"""
from collections import deque


class Node:
    def __init__(self, item, left=None, right=None):
        self.item = item
        self.left = left
        self.right = right


class BinaryTree:
    def __init__(self, root=None):
        self.root = root

    def preorder(self, node, visited=None) -> list:
        if visited is None:
            visited = []
        if node is not None:
            visited.append(node.item)            # 1) 방문
            self.preorder(node.left, visited)    # 2) 왼쪽
            self.preorder(node.right, visited)   # 3) 오른쪽
        return visited

    def inorder(self, node, visited=None) -> list:
        if visited is None:
            visited = []
        if node is not None:
            self.inorder(node.left, visited)
            visited.append(node.item)
            self.inorder(node.right, visited)
        return visited

    def postorder(self, node, visited=None) -> list:
        if visited is None:
            visited = []
        if node is not None:
            self.postorder(node.left, visited)
            self.postorder(node.right, visited)
            visited.append(node.item)
        return visited

    def levelorder(self, root) -> list:
        visited = []
        if root is None:
            return visited
        queue = deque([root])
        while queue:
            node = queue.popleft()
            visited.append(node.item)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        return visited

    def height(self, node) -> int:
        """노드 수 기준 높이 (빈 트리 = 0, 노드 하나 = 1)"""
        if node is None:
            return 0
        return max(self.height(node.left), self.height(node.right)) + 1

    def count_nodes(self, node) -> int:
        if node is None:
            return 0
        return 1 + self.count_nodes(node.left) + self.count_nodes(node.right)


def build_sample_tree() -> BinaryTree:
    nodes = {value: Node(value) for value in range(100, 900, 100)}
    nodes[100].left, nodes[100].right = nodes[200], nodes[300]
    nodes[200].left, nodes[200].right = nodes[400], nodes[500]
    nodes[300].left, nodes[300].right = nodes[600], nodes[700]
    nodes[400].left = nodes[800]
    return BinaryTree(nodes[100])


if __name__ == "__main__":
    tree = build_sample_tree()
    print('트리 높이 =', tree.height(tree.root))
    print('전위 순회:\t', *tree.preorder(tree.root))
    print('중위 순회:\t', *tree.inorder(tree.root))
    print('후위 순회:\t', *tree.postorder(tree.root))
    print('레벨 순회:\t', *tree.levelorder(tree.root))
