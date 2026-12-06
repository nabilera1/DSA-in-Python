"""
[프로그램 3-5] 데크(Deque, Double-Ended Queue) - collections.deque

양쪽 끝에서 넣고 빼는 연산이 모두 O(1) 이다.
- append / appendleft      : 오른쪽 / 왼쪽에 넣기
- pop / popleft            : 오른쪽 / 왼쪽에서 빼기
- extend / extendleft      : 여러 개를 한 번에 넣기 (extendleft 는 한 개씩 왼쪽에 넣으므로 순서가 뒤집힌다)
- rotate(k)                : 오른쪽으로 k 칸 회전 (음수면 왼쪽)
주의: 가운데 원소에 접근(dq[i])하는 것은 O(N) 이다.
"""
from collections import deque

if __name__ == "__main__":
    letters = deque('data')                  # deque(['d', 'a', 't', 'a'])
    print(''.join(letter.upper() for letter in letters))   # DATA

    letters.append('r')                      # 오른쪽에 r
    letters.appendleft('k')                  # 왼쪽에 k
    print(letters)                           # deque(['k', 'd', 'a', 't', 'a', 'r'])

    letters.pop()                            # r 제거
    letters.popleft()                        # k 제거
    print(letters[-1])                       # a
    print('x' in letters)                    # False

    letters.extend('structure')
    letters.extendleft(reversed('python'))   # reversed 로 한 번 뒤집어 넣어야 'python' 순서가 유지된다
    print(letters)
