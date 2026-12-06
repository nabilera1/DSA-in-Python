"""
[프로그램 7-8] LSD 기수 정렬 (Least Significant Digit Radix Sort)

- 비교를 하지 않는 정렬. 맨 오른쪽(가장 덜 중요한) 자리부터 한 자리씩 '안정적으로' 정렬한다.
- 각 자리는 계수 정렬(counting sort)로 정렬한다:
    1) 각 문자의 빈도를 센다
    2) 빈도를 누적해 '그 문자가 들어갈 시작 위치'를 구한다
    3) 앞에서부터 차례로 제자리에 복사한다 (앞에서부터 하므로 안정적)
- 시간 O(W * (N + R)),  W: 자릿수(문자 수), R: 문자 종류 수
- 각 단계가 안정 정렬이어야 앞 단계에서 정한 순서가 보존된다. 이것이 핵심이다.

원본 코드의 문제점과 수정 내용
- 원본의 누적 계산은 range(1, R) 로 count[R] 을 누적하지 않는다. 문자 코드가 R-1(127) 인
  문자가 없으면 문제가 없지만, 정확하게는 range(1, R + 1) 이어야 한다.
- ord() 값이 R 이상인 문자(한글 등)는 처리할 수 없으므로 검사하여 알려 준다.
"""


def lsd_sort(words: list, width: int, radix: int = 128, verbose: bool = False) -> list:
    size = len(words)
    buffer = [None] * size
    for position in reversed(range(width)):                # 오른쪽 자리부터
        count = [0] * (radix + 1)
        for word in words:                                 # 1) 빈도 (한 칸 밀어서 저장)
            code = ord(word[position])
            if code >= radix:
                raise ValueError(f'문자 {word[position]!r} 의 코드가 radix({radix}) 이상')
            count[code + 1] += 1
        for code in range(1, radix + 1):                   # 2) 누적 -> 시작 위치
            count[code] += count[code - 1]
        for word in words:                                 # 3) 안정적으로 복사
            code = ord(word[position])
            buffer[count[code]] = word
            count[code] += 1
        words[:] = buffer
        if verbose:
            print('%d번째 문자:\t' % position, ' '.join(words))
    return words


if __name__ == "__main__":
    airports = ['ICN', 'SFO', 'LAX', 'FRA', 'SIN', 'ROM', 'HKG', 'TLV',
                'SYD', 'MEX', 'LHR', 'NRT', 'JFK', 'PEK', 'BER', 'MOW']
    print('정렬 전:\t', ' '.join(airports))
    lsd_sort(airports, width=3, verbose=True)
