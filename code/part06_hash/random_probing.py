"""
[프로그램 6-5, 6-6] 개방 주소 방식: 랜덤 조사 (Random Probing)

- 충돌 시 '의사 난수'만큼 떨어진 곳을 조사한다: (h(key) + offset_j) % M
- 삽입할 때와 탐색할 때 같은 난수 수열을 써야 같은 위치들을 같은 순서로 조사할 수 있다.
  그래서 매 연산마다 같은 시드(seed)로 난수 생성기를 새로 만든다.
- 모든 키가 같은 오프셋 수열을 쓰므로 해시값이 같은 키끼리는 여전히 같은 경로를 따른다(2차 군집화).

원본 코드와 달라진 점
- 원본은 random.seed(1000) 으로 '전역' 난수 상태를 매번 초기화했다. 그러면 프로그램의 다른 곳에서
  쓰는 random 도 영향을 받는다(부작용). -> random.Random(1000) 으로 이 연산만의 생성기를 만든다.
- 시도 횟수 20 고정을 테이블 크기 기준으로 바꾸었다.
"""
import random

SEED = 1000


class RandProbing:
    def __init__(self, size: int):
        self.capacity = size
        self.keys = [None] * size
        self.values = [None] * size
        self.count = 0

    def hash(self, key) -> int:
        return key % self.capacity

    def _probe(self, key):
        start = self.hash(key)
        generator = random.Random(SEED)        # 매번 같은 수열을 다시 만든다
        yield start
        for _ in range(self.capacity * 2):     # 난수이므로 넉넉히 시도
            yield (start + generator.randint(1, 99)) % self.capacity

    def put(self, key, value):
        for slot in self._probe(key):
            if self.keys[slot] is None:
                self.keys[slot], self.values[slot] = key, value
                self.count += 1
                return
            if self.keys[slot] == key:
                self.values[slot] = value
                return
        raise OverflowError('빈칸을 찾지 못함')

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
    table = RandProbing(13)
    for key, fruit in [(25, 'grape'), (37, 'apple'), (18, 'banana'), (55, 'cherry'),
                       (22, 'mango'), (35, 'lime'), (50, 'orange'), (63, 'watermelon')]:
        table.put(key, fruit)
    print('탐색 결과:')
    print('50의 data =', table.get(50))
    print('63의 data =', table.get(63))
    print('해시 테이블:')
    table.print_table()
