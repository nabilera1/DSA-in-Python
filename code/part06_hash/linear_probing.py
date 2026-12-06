"""
[프로그램 6-1, 6-2] 해시 테이블 - 개방 주소 방식: 선형 조사 (Linear Probing)

- 해시 함수 h(key) = key % M  (나눗셈 방법, M 은 소수가 좋다)
- 충돌이 나면 바로 다음 칸을 본다:  (h(key) + j) % M,  j = 0, 1, 2, ...
- 단점: 1차 군집화(primary clustering) - 연속으로 찬 칸이 뭉쳐 점점 길어진다.

삭제가 까다로운 이유
- 그냥 None 으로 비우면, 그 뒤로 밀려나 저장된 키를 찾다가 빈칸에서 '없다'고 잘못 판단한다.
- 그래서 '삭제됨' 표시(DELETED)를 남긴다. 탐색은 DELETED 를 지나쳐 계속 가고,
  삽입은 DELETED 칸을 다시 사용할 수 있다.

원본 코드의 문제점과 수정 내용
1) 원본 delete 는 j 를 먼저 증가시킨 뒤 위치를 계산해 '바로 다음 칸'을 건너뛰고 검사했다.
   (초기 위치, +2, +3 ... 순서로 검사) -> 같은 클러스터의 키를 못 찾는 경우가 생긴다.
   또 테이블이 가득 차면 끝나지 않는 무한 루프가 될 수 있다.
2) 원본 put 은 '$'(삭제 표시) 칸을 만나면 바로 넣었다. 그런데 같은 키가 그 뒤 칸에 이미 있으면
   같은 키가 두 번 저장된다. -> 끝까지 확인한 뒤 처음 만난 삭제 칸에 넣도록 수정했다.
3) 삭제 표시로 문자열 '$' 를 쓰면 '$' 자체를 키로 쓸 수 없다. -> 전용 객체 DELETED 사용.
4) 테이블이 가득 차서 넣을 수 없을 때 아무 알림 없이 끝났다. -> 예외 발생.
"""

DELETED = object()      # 삭제 표시용 유일한 객체


class LinearProbing:
    def __init__(self, size: int):
        self.capacity = size
        self.keys = [None] * size       # 키 저장
        self.values = [None] * size     # 키에 연결된 데이터 저장

    def hash(self, key) -> int:
        return key % self.capacity

    def _probe(self, key):
        """key 의 조사 순서대로 위치를 하나씩 만들어 낸다. 최대 capacity 번."""
        start = self.hash(key)
        for step in range(self.capacity):
            yield (start + step) % self.capacity

    def put(self, key, value):
        first_deleted = None
        for slot in self._probe(key):
            if self.keys[slot] is None:                 # 빈칸: 키가 없다는 것이 확실함
                target = slot if first_deleted is None else first_deleted
                self.keys[target], self.values[target] = key, value
                return
            if self.keys[slot] is DELETED:
                if first_deleted is None:
                    first_deleted = slot                # 재사용 후보로 기억만 해 둔다
            elif self.keys[slot] == key:                # 이미 있는 키: 값만 갱신
                self.values[slot] = value
                return
        if first_deleted is not None:                   # 빈칸은 없었지만 삭제 칸은 있었음
            self.keys[first_deleted], self.values[first_deleted] = key, value
            return
        raise OverflowError('해시 테이블이 가득 참')

    def get(self, key):
        for slot in self._probe(key):
            if self.keys[slot] is None:
                return None                             # 빈칸을 만나면 탐색 실패
            if self.keys[slot] is not DELETED and self.keys[slot] == key:
                return self.values[slot]
        return None

    def delete(self, key) -> bool:
        for slot in self._probe(key):
            if self.keys[slot] is None:
                return False                            # 없는 키
            if self.keys[slot] is not DELETED and self.keys[slot] == key:
                self.keys[slot] = DELETED
                self.values[slot] = None
                return True
        return False

    def table(self) -> list:
        return ['$' if key is DELETED else key for key in self.keys]

    def print_table(self):
        print(' '.join('{:>4}'.format(index) for index in range(self.capacity)))
        print(' '.join('{:>4}'.format(str(key)) for key in self.table()))


if __name__ == "__main__":
    table = LinearProbing(13)
    for key, fruit in [(25, 'grape'), (37, 'apple'), (18, 'banana'), (55, 'cherry'),
                       (22, 'mango'), (35, 'lime'), (50, 'orange'), (63, 'watermelon')]:
        table.put(key, fruit)
    print('탐색 결과:')
    print('50의 data =', table.get(50))
    print('63의 data =', table.get(63))
    print('해시 테이블:')
    table.print_table()
    table.delete(37)
    print('37 삭제 후 50 탐색:', table.get(50))   # 삭제 표시 덕분에 여전히 찾을 수 있다
    table.print_table()
