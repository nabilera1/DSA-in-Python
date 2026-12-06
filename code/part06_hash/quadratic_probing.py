"""
[프로그램 6-3, 6-4] 개방 주소 방식: 이차 조사 (Quadratic Probing)

- 충돌 시 조사 위치: (h(key) + j*j) % M,  j = 0, 1, 2, 3, ...  -> 1, 4, 9, 16 칸씩 떨어진 곳
- 1차 군집화는 줄지만, 같은 해시값을 가진 키들은 똑같은 순서로 조사하는 '2차 군집화'가 생긴다.
- 주의: 이차 조사는 테이블의 모든 칸을 방문한다는 보장이 없다.
  M 이 소수이고 적재율(채워진 비율)이 1/2 이하이면 빈칸을 반드시 찾는다는 성질이 알려져 있다.

원본 코드와 달라진 점
- 원본은 시도 횟수를 20 으로 고정했다. 테이블 크기와 무관한 상수라서 큰 테이블에서는 너무 적고
  작은 테이블에서는 의미 없는 반복을 한다. -> 시도 횟수를 테이블 크기 M 으로 바꾸었다.
- 넣을 곳을 찾지 못하면 조용히 끝나던 것을 예외 발생으로 바꾸었다.
"""


class QuadProbing:
    def __init__(self, size: int):
        self.capacity = size
        self.keys = [None] * size
        self.values = [None] * size
        self.count = 0

    def hash(self, key) -> int:
        return key % self.capacity

    def _probe(self, key):
        start = self.hash(key)
        for step in range(self.capacity):
            yield (start + step * step) % self.capacity

    def put(self, key, value):
        for slot in self._probe(key):
            if self.keys[slot] is None:
                self.keys[slot], self.values[slot] = key, value
                self.count += 1
                return
            if self.keys[slot] == key:
                self.values[slot] = value
                return
        raise OverflowError('빈칸을 찾지 못함 (적재율을 낮추거나 테이블을 키울 것)')

    def get(self, key):
        for slot in self._probe(key):
            if self.keys[slot] is None:
                return None
            if self.keys[slot] == key:
                return self.values[slot]
        return None

    def print_table(self):
        print(' '.join('{:>4}'.format(index) for index in range(self.capacity)))
        print(' '.join('{:>4}'.format(str(key)) for key in self.keys))


if __name__ == "__main__":
    table = QuadProbing(13)
    for key, fruit in [(25, 'grape'), (37, 'apple'), (18, 'banana'), (55, 'cherry'),
                       (22, 'mango'), (35, 'lime'), (50, 'orange'), (63, 'watermelon')]:
        table.put(key, fruit)
    print('탐색 결과:')
    print('50의 data =', table.get(50))
    print('63의 data =', table.get(63))
    print('해시 테이블:')
    table.print_table()
