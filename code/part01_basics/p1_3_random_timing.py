"""
[프로그램 1-3] 의사 난수 생성과 수행 시간 측정

학습 목표
- random 모듈로 테스트 데이터를 만들고, time 모듈로 실행 시간을 잰다.
- '의사(pseudo) 난수'는 시드(seed)가 같으면 항상 같은 수열이 나온다.
  실험을 재현하고 싶을 때는 고정된 시드를, 매번 다른 값을 원할 때는 시각을 시드로 쓴다.

원본 코드와 달라진 점
- 짧은 시간을 잴 때는 time.time() 보다 정밀한 time.perf_counter() 를 쓰는 것이 권장된다.
- 측정 대상 예시로 '정렬'을 넣어 실제로 시간이 측정되도록 하였다.
"""
import random
import time


def make_random_list(count: int, low: int = 1, high: int = 1000, seed=None) -> list:
    """low 이상 high 이하의 정수 count 개로 이루어진 리스트를 만든다."""
    generator = random.Random(seed)   # 시드가 None 이면 시스템 시각 등으로 초기화
    return [generator.randint(low, high) for _ in range(count)]


if __name__ == "__main__":
    data = make_random_list(100, seed=2026)   # 시드를 고정하면 결과를 재현할 수 있다
    print(data[:10])

    start_time = time.perf_counter()
    # ---- 시간을 측정할 부분 ----
    sorted_data = sorted(data)
    # ---------------------------
    elapsed = time.perf_counter() - start_time
    print(f"--- {elapsed:.6f} seconds ---")
