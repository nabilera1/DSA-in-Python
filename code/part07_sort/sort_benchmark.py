"""
[보충 학습] 정렬 알고리즘 실행 시간 비교 실험

입력 크기를 늘려 가며 O(N^2) 정렬과 O(N log N) 정렬, 그리고 파이썬 내장 sorted 를 비교한다.
- 내장 sorted 는 C 로 구현된 Timsort 계열(3.11 부터 Powersort 합병 정책) 정렬이라 가장 빠르다.
- 대회에서는 직접 구현보다 sorted / list.sort 를 쓰고, key 매개변수를 잘 활용하는 것이 중요하다.
"""
import random
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from insertion_sort import insertion_sort          # noqa: E402
from merge_sort import sort as merge_sort          # noqa: E402
from quick_sort import randomized_quick_sort       # noqa: E402
from selection_sort import selection_sort          # noqa: E402
from shell_sort import shell_sort                  # noqa: E402


def measure(sort_function, data: list) -> float:
    copied = list(data)
    start = time.perf_counter()
    sort_function(copied)
    elapsed = time.perf_counter() - start
    assert copied == sorted(data)
    return elapsed


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    algorithms = {
        'selection': selection_sort,
        'insertion': insertion_sort,
        'shell': shell_sort,
        'merge': merge_sort,
        'quick': lambda values: randomized_quick_sort(values, 0, len(values) - 1),
        'built-in': lambda values: values.sort(),
    }
    print(f"{'N':>7}" + ''.join(f'{name:>11}' for name in algorithms))
    for size in [500, 1000, 2000, 4000]:
        data = [random.randint(1, 10**6) for _ in range(size)]
        row = f'{size:>7}'
        for function in algorithms.values():
            row += f'{measure(function, data):>11.4f}'
        print(row)
