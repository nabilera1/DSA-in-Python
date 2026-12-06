"""
code/ 폴더의 모든 구현을 무작위 입력으로 검증하는 테스트 (교사용)
실행: 저장소 최상위 폴더에서  python tests/test_all.py   (또는 pytest tests)
"""
import heapq
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent / 'code'
for folder in sorted(ROOT.iterdir()):
    if folder.is_dir():
        sys.path.insert(0, str(folder))
sys.setrecursionlimit(10000)

import singly_linked_list, doubly_linked_list, circular_linked_list, josephus      # noqa
import list_stack, linked_stack, linked_queue, list_queue, stack_applications      # noqa
import binary_tree, binary_heap, heapq_priority_queue                              # noqa
import bst, avl, binary_search                                                     # noqa
import linear_probing, quadratic_probing, random_probing, chaining, dict_set_in_contest  # noqa
import selection_sort, insertion_sort, shell_sort, heap_sort, heapq_sort, merge_sort, quick_sort, lsd_radix_sort  # noqa
import dfs, bfs, connected_components, topological_sort, kruskal, prim, dijkstra, floyd_warshall  # noqa
import recursion_examples, p1_5_island_tour                                         # noqa

RNG = random.Random(20261206)


def test_recursion():
    assert recursion_examples.factorial(10) == 3628800
    assert [recursion_examples.fibonacci_memo(index) for index in range(10)] == [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    for disks in range(1, 8):
        assert len(recursion_examples.hanoi(disks, 'A', 'B', 'C', [])) == 2 ** disks - 1


def test_linked_lists():
    for _ in range(300):
        model, slist = [], singly_linked_list.SList()
        for _ in range(30):
            op = RNG.random()
            if op < 0.5:
                value = RNG.randint(0, 9)
                slist.insert_front(value)
                model.insert(0, value)
            elif model:
                assert slist.delete_front() == model.pop(0)
            assert slist.to_list() == model and slist.size() == len(model)
    dl = doubly_linked_list.DList()
    model = []
    for _ in range(500):
        if RNG.random() < 0.6:
            value = RNG.randint(0, 99)
            dl.insert_before(dl.tail, value)
            model.append(value)
        elif model:
            assert dl.delete(dl.head.next) == model.pop(0)
        assert dl.to_list() == model
    cl = circular_linked_list.CList()
    for value in range(5):
        cl.insert(value)
    assert cl.to_list() == [4, 3, 2, 1, 0]
    for people in range(1, 30):
        for step in range(1, 6):
            order = josephus.josephus_linked(people, step)
            assert order == josephus.josephus_deque(people, step)
            assert order[-1] == josephus.josephus_survivor(people, step)


def test_stack_queue():
    for stack in (list_stack.ListStack(), linked_stack.LinkedStack()):
        model = []
        for _ in range(500):
            if RNG.random() < 0.6:
                value = RNG.randint(0, 9)
                stack.push(value)
                model.append(value)
            elif model:
                assert stack.pop() == model.pop()
    queue = linked_queue.LinkedQueue()
    model = []
    for _ in range(500):
        if RNG.random() < 0.6:
            value = RNG.randint(0, 9)
            queue.add(value)
            model.append(value)
        elif model:
            assert queue.remove() == model.pop(0)
    assert stack_applications.is_balanced('([]{()})') and not stack_applications.is_balanced('(]')
    for _ in range(200):
        values = [RNG.randint(1, 20) for _ in range(RNG.randint(1, 15))]
        brute = [next((later for later in values[index + 1:] if later > value), -1) for index, value in enumerate(values)]
        assert stack_applications.next_greater(values) == brute
    assert stack_applications.evaluate_postfix(stack_applications.infix_to_postfix(list('2*(3+4)-5'))) == 9


def test_tree_heap():
    tree = binary_tree.build_sample_tree()
    assert tree.levelorder(tree.root) == [100, 200, 300, 400, 500, 600, 700, 800]
    assert tree.height(tree.root) == 4
    start = p1_5_island_tour.build_map()
    assert ''.join(p1_5_island_tour.course_b(start, [])) == 'NUFATEHZSKY'
    for _ in range(200):
        keys = [RNG.randint(0, 50) for _ in range(RNG.randint(1, 25))]
        heap = binary_heap.BHeap([[key, str(key)] for key in keys])
        heap.create_heap()
        out = []
        for _ in range(len(keys)):
            out.append(heap.delete_min()[0])
            if RNG.random() < 0.3:
                extra = RNG.randint(0, 50)
                heap.insert([extra, 'x'])
                keys.append(extra)
        while heap.size:
            out.append(heap.delete_min()[0])
        assert sorted(out) == sorted(keys)
    assert heapq_priority_queue.merge_cost([10, 20, 40]) == 100


def _avl_check(tree, node):
    if node is None:
        return 0
    left = _avl_check(tree, node.left)
    right = _avl_check(tree, node.right)
    assert abs(left - right) <= 1 and node.height == max(left, right) + 1
    return max(left, right) + 1


def test_search_trees():
    for _ in range(200):
        model, plain, balanced = {}, bst.BST(), avl.AVL()
        for _ in range(60):
            key = RNG.randint(0, 40)
            if RNG.random() < 0.65:
                model[key] = key * 10
                plain.put(key, key * 10)
                balanced.put(key, key * 10)
            else:
                model.pop(key, None)
                plain.delete(key)
                balanced.delete(key)
            assert plain.inorder(plain.root) == sorted(model)
            assert balanced.inorder(balanced.root) == sorted(model)
            _avl_check(balanced, balanced.root)
        for key in range(41):
            assert plain.get(key) == model.get(key) == balanced.get(key)
    sorted_values = sorted(RNG.randint(0, 30) for _ in range(40))
    import bisect
    for target in range(-2, 33):
        assert binary_search.lower_bound(sorted_values, target) == bisect.bisect_left(sorted_values, target)


def test_hash_tables():
    for table_class in (linear_probing.LinearProbing, quadratic_probing.QuadProbing,
                        random_probing.RandProbing, chaining.Chaining):
        for _ in range(100):
            table, model = table_class(31), {}
            for _ in range(14):
                key = RNG.randint(0, 200)
                table.put(key, key + 1)
                model[key] = key + 1
            for key in range(201):
                assert table.get(key) == model.get(key)
    for _ in range(300):
        table, model = linear_probing.LinearProbing(13), {}
        for _ in range(40):
            key = RNG.choice([0, 13, 26, 39, 1, 14, 2, 52])
            if RNG.random() < 0.6 and (key in model or len(model) < 13):
                table.put(key, RNG.randint(0, 9))
                model[key] = table.get(key)
            else:
                assert table.delete(key) == (key in model)
                model.pop(key, None)
            for probe in [0, 13, 26, 39, 1, 14, 2, 52]:
                assert table.get(probe) == model.get(probe)
            assert sum(1 for stored in table.keys if stored is not None and stored is not linear_probing.DELETED) == len(model)
    assert dict_set_in_contest.two_sum([3, 2, 4], 6) == (1, 2)


def test_sorts():
    for _ in range(500):
        data = [RNG.randint(-20, 20) for _ in range(RNG.randint(0, 40))]
        expected = sorted(data)
        assert selection_sort.selection_sort(list(data)) == expected
        assert insertion_sort.insertion_sort(list(data)) == expected
        assert insertion_sort.insertion_sort_shift(list(data)) == expected
        assert shell_sort.shell_sort(list(data)) == expected
        assert heap_sort.heap_sort([None] + data)[1:] == expected
        assert heapq_sort.heapq_sort(data) == expected
        assert merge_sort.sort(list(data)) == expected
        copied = list(data)
        quick_sort.quick_sort(copied, 0, len(copied) - 1)
        assert copied == expected
        copied = list(data)
        quick_sort.randomized_quick_sort(copied, 0, len(copied) - 1)
        assert copied == expected
        brute = sum(1 for left in range(len(data)) for right in range(left + 1, len(data)) if data[left] > data[right])
        assert merge_sort.count_inversions(list(data)) == brute
        words = [''.join(RNG.choice('ABC') for _ in range(3)) for _ in range(RNG.randint(0, 20))]
        assert lsd_radix_sort.lsd_sort(list(words), 3) == sorted(words)


def _random_graph(size, edge_prob, directed=False, max_weight=9):
    graph = [[] for _ in range(size)]
    for start in range(size):
        for end in range(size):
            if start != end and (directed or start < end) and RNG.random() < edge_prob:
                weight = RNG.randint(1, max_weight)
                graph[start].append((end, weight))
                if not directed:
                    graph[end].append((start, weight))
    return graph


def test_graphs():
    for _ in range(200):
        size = RNG.randint(1, 12)
        weighted = _random_graph(size, 0.3)
        plain = [[end for end, _ in edges] for edges in weighted]
        order = dfs.dfs_all(plain)
        assert sorted(order) == list(range(size))
        assert sorted(bfs.bfs_all(plain)) == list(range(size))
        components = connected_components.connected_components(plain)
        assert sorted(vertex for comp in components for vertex in comp) == list(range(size))
        matrix = [[0 if row == col else floyd_warshall.INF for col in range(size)] for row in range(size)]
        for start in range(size):
            for end, weight in weighted[start]:
                matrix[start][end] = min(matrix[start][end], weight)
        all_pairs = floyd_warshall.floyd_warshall(matrix)
        for source in range(size):
            dist_a, _ = dijkstra.dijkstra_array(weighted, source)
            assert dist_a == dijkstra.dijkstra_heap(weighted, source) == all_pairs[source]
            hops = bfs.bfs_distance(plain, source)
            assert all((hops[vertex] == -1) == (dist_a[vertex] == dijkstra.INF) for vertex in range(size))
        if len(components) == 1:
            edges = [(start, end, weight) for start in range(size) for end, weight in weighted[start] if start < end]
            _, cost_k = kruskal.kruskal(size, edges)
            _, cost_p = prim.prim_array(weighted)
            assert cost_k == cost_p == prim.prim_heap(weighted)
        dag = [[end for end in range(start + 1, size) if RNG.random() < 0.3] for start in range(size)]
        perm = list(range(size))
        RNG.shuffle(perm)
        relabeled = [[] for _ in range(size)]
        for start in range(size):
            relabeled[perm[start]] = [perm[end] for end in dag[start]]
        for topo in (topological_sort.topological_sort_dfs(relabeled), topological_sort.topological_sort_kahn(relabeled)):
            position = {vertex: index for index, vertex in enumerate(topo)}
            assert all(position[start] < position[end] for start in range(size) for end in relabeled[start])
    assert topological_sort.topological_sort_kahn([[1], [0]]) is None


if __name__ == '__main__':
    tests = [value for name, value in sorted(globals().items()) if name.startswith('test_')]
    for test in tests:
        test()
        print('통과:', test.__name__)
    print(f'전체 {len(tests)}개 테스트 그룹 통과')
