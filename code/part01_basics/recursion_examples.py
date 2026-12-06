"""
[보충 학습] 순환(재귀)의 대표 예제 모음 - 강의 PPT 1.5절 '순환' 내용 보충

1) 팩토리얼        n! = n * (n-1)!
2) 피보나치 수     단순 순환은 O(2^n), 메모이제이션을 하면 O(n)
3) 하노이 탑       원판 n개를 옮기는 최소 이동 횟수는 2^n - 1
4) 리스트 합       '첫 원소 + 나머지의 합' 형태로 문제를 작게 만든다

대회 팁
- 파이썬의 기본 재귀 깊이 한도는 1000 정도이다. 깊은 재귀가 필요하면
  sys.setrecursionlimit(10**6) 을 쓰거나 반복문(스택)으로 바꾼다.
"""
from functools import lru_cache


def factorial(number: int) -> int:
    """number! 을 순환으로 계산한다. number >= 0"""
    if number <= 1:                       # 기저 사례: 0! = 1! = 1
        return 1
    return number * factorial(number - 1)


def fibonacci_naive(index: int) -> int:
    """F(0)=0, F(1)=1, F(n)=F(n-1)+F(n-2). 같은 값을 여러 번 다시 계산하므로 느리다."""
    if index < 2:
        return index
    return fibonacci_naive(index - 1) + fibonacci_naive(index - 2)


@lru_cache(maxsize=None)
def fibonacci_memo(index: int) -> int:
    """한 번 계산한 값을 기억(메모이제이션)해 두므로 O(n) 에 계산된다."""
    if index < 2:
        return index
    return fibonacci_memo(index - 1) + fibonacci_memo(index - 2)


def hanoi(disk_count: int, source: str, via: str, target: str, moves: list) -> list:
    """원판 disk_count 개를 source 에서 target 으로 옮기는 순서를 moves 에 기록한다.

    1) 위의 disk_count-1 개를 via 로 옮기고
    2) 가장 큰 원판을 target 으로 옮긴 다음
    3) via 에 있던 disk_count-1 개를 target 으로 옮긴다.
    """
    if disk_count == 0:
        return moves
    hanoi(disk_count - 1, source, target, via, moves)
    moves.append((source, target))
    hanoi(disk_count - 1, via, source, target, moves)
    return moves


def recursive_sum(values: list) -> int:
    """리스트의 합 = 첫 원소 + 나머지 리스트의 합"""
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])


if __name__ == "__main__":
    print(factorial(5))                       # 120
    print(fibonacci_naive(10), fibonacci_memo(90))
    moves = hanoi(3, 'A', 'B', 'C', [])
    print(len(moves), moves)                  # 7 번 이동
    print(recursive_sum([3, 1, 4, 1, 5]))     # 14
