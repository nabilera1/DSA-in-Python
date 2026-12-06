"""
[프로그램 1-2] 파이썬 리스트의 기본 연산

학습 목표
- 파이썬 list 는 '동적 배열(dynamic array)'이다. 연속된 메모리에 원소를 저장한다.
- 연산마다 걸리는 시간이 다르다는 점이 자료구조 공부의 출발점이다.

  연산                    예시                 시간 복잡도
  ---------------------   ------------------   -----------
  인덱스로 읽기           numbers[0]           O(1)
  맨 뒤에 추가            numbers.append(x)    평균 O(1)
  맨 뒤에서 삭제          numbers.pop()        O(1)
  맨 앞에서 삭제          numbers.pop(0)       O(N)  <- 뒤의 원소를 모두 한 칸씩 당겨야 함
  길이                    len(numbers)         O(1)
"""

if __name__ == "__main__":
    empty_list = []                   # 비어 있는 리스트
    fixed_slots = [None] * 10         # 크기 10, 모든 칸이 None 으로 초기화된 리스트
    numbers = [40, 10, 70, 60]        # 정수 4개로 초기화된 리스트

    print(numbers[0])                 # 40 : 첫 번째 원소
    print(numbers[-1])                # 60 : 음수 인덱스 -1 은 마지막 원소

    numbers.pop()                     # 마지막 원소 60 삭제      -> [40, 10, 70]
    numbers.pop(0)                    # 첫 번째 원소 40 삭제     -> [10, 70]
    numbers.append(90)                # 맨 뒤에 90 추가          -> [10, 70, 90]

    print(len(numbers))               # 3
    print(numbers)                    # [10, 70, 90]
    print(len(empty_list), len(fixed_slots))  # 0 10
