"""
[보충 학습 / 대회 필수] 이진 탐색 - 강의 PPT 5.1절 보충

정렬된 리스트에서 가운데 값과 비교하여 탐색 범위를 절반씩 줄인다. O(log N)

대회에서 정말 많이 쓰는 형태
1) lower_bound(target): target 이상인 첫 위치  -> bisect.bisect_left
2) upper_bound(target): target 초과인 첫 위치  -> bisect.bisect_right
   target 의 개수 = upper_bound - lower_bound  (백준 10816 숫자 카드 2)
3) 매개변수 탐색(parametric search): "조건을 만족하는 최댓값/최솟값"을 이진 탐색으로 찾기
   (백준 1654 랜선 자르기, 2805 나무 자르기)

흔한 실수
- while low <= high 와 while low < high 를 섞어 써서 무한 루프에 빠지는 것.
  아래 lower_bound 처럼 '반열린 구간 [low, high)' 하나만 정해서 일관되게 쓰는 것을 권장한다.
"""
import bisect


def binary_search(sorted_values: list, target) -> int:
    """target 의 인덱스를 반환. 없으면 -1"""
    low, high = 0, len(sorted_values) - 1        # 닫힌 구간 [low, high]
    while low <= high:
        mid = (low + high) // 2
        if sorted_values[mid] == target:
            return mid
        if sorted_values[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1


def lower_bound(sorted_values: list, target) -> int:
    """target 이상인 값이 처음 나오는 인덱스. 모두 작으면 len(sorted_values)"""
    low, high = 0, len(sorted_values)            # 반열린 구간 [low, high)
    while low < high:
        mid = (low + high) // 2
        if sorted_values[mid] < target:
            low = mid + 1
        else:
            high = mid
    return low


def max_cut_height(tree_heights: list, need: int) -> int:
    """나무 자르기(백준 2805 유형): 절단기 높이 H 로 잘랐을 때 얻는 나무 길이 합이
    need 이상이 되는 H 의 최댓값. 조건이 'H 가 작을수록 만족' 하는 단조성을 이용한다."""
    low, high = 0, max(tree_heights)
    answer = 0
    while low <= high:
        mid = (low + high) // 2
        gained = sum(height - mid for height in tree_heights if height > mid)
        if gained >= need:          # 충분하면 더 높여 본다
            answer = mid
            low = mid + 1
        else:
            high = mid - 1
    return answer


if __name__ == "__main__":
    data = [1, 3, 3, 3, 5, 8, 13]
    print(binary_search(data, 8), binary_search(data, 4))         # 5 -1
    print(lower_bound(data, 3), bisect.bisect_left(data, 3))      # 1 1
    print(bisect.bisect_right(data, 3) - bisect.bisect_left(data, 3))   # 3 (3의 개수)
    print(max_cut_height([20, 15, 10, 17], 7))                    # 15
