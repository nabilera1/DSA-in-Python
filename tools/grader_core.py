# ---------------------------------------------------------------
# 자동 채점 도구 - "파이썬으로 배우는 자료구조와 알고리즘 이야기"
# 이 코드는 노트북 맨 위 '채점 도구 준비' 셀에 그대로 들어갑니다.
# 학생은 이 셀을 실행만 하면 됩니다.
# ---------------------------------------------------------------
import copy
import hashlib
import random
import signal
import sys
import time

sys.setrecursionlimit(100000)
SCORES = {}


class _TimeLimit(Exception):
    pass


def _alarm_handler(signum, frame):
    raise _TimeLimit()


def _normalize(value):
    """튜플/리스트 구분, 실수 오차를 무시하고 비교하기 위한 정규화"""
    if isinstance(value, (list, tuple)):
        return [_normalize(item) for item in value]
    if isinstance(value, float):
        if value == float('inf'):
            return 'INF'
        return round(value, 6)
    if isinstance(value, dict):
        return {key: _normalize(item) for key, item in sorted(value.items())}
    return value


def _digest(value):
    return hashlib.sha256(repr(_normalize(value)).encode('utf-8')).hexdigest()[:20]


def _short(value, limit=160):
    text = repr(value)
    return text if len(text) <= limit else text[:limit] + ' ...'


def _run(call, func, args, time_limit):
    use_alarm = hasattr(signal, 'SIGALRM')
    if use_alarm:
        signal.signal(signal.SIGALRM, _alarm_handler)
        signal.setitimer(signal.ITIMER_REAL, time_limit)
    start = time.perf_counter()
    try:
        result = call(func, *copy.deepcopy(args))
    finally:
        if use_alarm:
            signal.setitimer(signal.ITIMER_REAL, 0)
    return result, time.perf_counter() - start


def check(problem_id, func):
    """problem_id 문제의 예제 테스트와 채점 테스트를 실행한다."""
    spec = PROBLEMS[problem_id]
    call = spec['call']
    limit = spec['time_limit']
    print(f"[{problem_id}] {spec['title']}")
    passed_examples = 0
    for number, (args, expected) in enumerate(spec['examples'], 1):
        try:
            result, _ = _run(call, func, args, limit)
        except _TimeLimit:
            print(f'  예제 {number}: 시간 초과 ({limit}초)')
            continue
        except Exception as error:                      # 학생 코드의 오류를 보여 준다
            print(f'  예제 {number}: 실행 오류 -> {type(error).__name__}: {error}')
            continue
        if _normalize(result) == _normalize(expected):
            passed_examples += 1
            print(f'  예제 {number}: 통과')
        else:
            print(f'  예제 {number}: 틀림')
            print(f'      입력   : {_short(args)}')
            print(f'      기대값 : {_short(expected)}')
            print(f'      내 답  : {_short(result)}')
    hidden = spec['hidden']()
    passed_hidden, slowest, shown = 0, 0.0, 0
    for number, (args, answer_hash) in enumerate(zip(hidden, spec['hidden_hashes']), 1):
        try:
            result, elapsed = _run(call, func, args, limit)
            slowest = max(slowest, elapsed)
        except _TimeLimit:
            print(f'  채점 {number}: 시간 초과 ({limit}초) - 더 효율적인 방법을 생각해 보세요')
            continue
        except Exception as error:
            print(f'  채점 {number}: 실행 오류 -> {type(error).__name__}: {error}')
            print(f'      입력   : {_short(args)}')
            continue
        if _digest(result) == answer_hash:
            passed_hidden += 1
        elif shown < 3:                                 # 틀린 테스트는 3개까지만 자세히 보여 준다
            shown += 1
            print(f'  채점 {number}: 틀림  입력: {_short(args)}')
            print(f'      내 답  : {_short(result)}')
    total = len(spec['examples']) + len(hidden)
    score = passed_examples + passed_hidden
    SCORES[problem_id] = (score, total)
    verdict = '정답' if score == total else '다시 도전'
    print(f'  결과: 예제 {passed_examples}/{len(spec["examples"])}, '
          f'채점 {passed_hidden}/{len(hidden)}  ->  {verdict}  (가장 오래 걸린 테스트 {slowest:.3f}초)')


def check_quiz(answers):
    """퀴즈 답안 채점. answers = {1: 'B', 2: 'A', ...}"""
    correct = 0
    for number in sorted(QUIZ_HASHES):
        given = str(answers.get(number, '')).strip().upper()
        is_right = hashlib.sha256(f'{number}:{given}'.encode()).hexdigest()[:20] == QUIZ_HASHES[number]
        correct += is_right
        print(f'  {number}번: {"O" if is_right else "X"}' + ('' if given else '  (답을 입력하지 않음)'))
    SCORES['quiz'] = (correct, len(QUIZ_HASHES))
    print(f'퀴즈 점수: {correct} / {len(QUIZ_HASHES)}')


def show_score():
    """지금까지 채점한 결과를 표로 보여 준다."""
    print(f'{"문제":<10}{"점수":>10}  결과')
    for problem_id in ['quiz'] + list(PROBLEMS):
        if problem_id in SCORES:
            score, total = SCORES[problem_id]
            print(f'{problem_id:<10}{score:>5}/{total:<4}  {"완료" if score == total else "진행 중"}')
        else:
            print(f'{problem_id:<10}{"-":>10}  아직 채점하지 않음')
