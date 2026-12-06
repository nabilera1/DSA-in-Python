"""
실습 노트북 생성기 (교사용)

tools/problem_specs/partNN.py 에 적힌 문제 명세로부터
  notebooks/partNN_practice.ipynb   (학생용: 빈 함수 + 자동 채점)
  notebooks/solutions/partNN_solution.ipynb (교사용: 모범 답안 + 풀이 설명)
을 만든다. 만들기 전에 모범 답안이 예제와 채점 테스트를 모두 통과하는지 검사한다.

실행: 저장소 최상위 폴더에서  python tools/build_notebooks.py
"""
import copy
import hashlib
import importlib
import inspect
import random
import sys
from pathlib import Path

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
sys.setrecursionlimit(100000)

REPO = 'nabilera1/DSA-in-Python'
BRANCH = 'main'
GRADER_SOURCE = (ROOT / 'tools' / 'grader_core.py').read_text(encoding='utf-8')
grader_ns = {}
exec(GRADER_SOURCE, grader_ns)
_normalize, _digest = grader_ns['_normalize'], grader_ns['_digest']


def colab_badge(path: str) -> str:
    url = f'https://colab.research.google.com/github/{REPO}/blob/{BRANCH}/{path}'
    return f'[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)]({url})'


def quiz_hash(number: int, answer: str) -> str:
    return hashlib.sha256(f'{number}:{answer.strip().upper()}'.encode()).hexdigest()[:20]


def build_part(module_name: str):
    spec = importlib.import_module(f'problem_specs.{module_name}')
    part = spec.PART
    helper_src = getattr(spec, 'HELPERS', '').strip()

    # ---------- 모범 답안 검증 + 정답 해시 계산 ----------
    hidden_meta = {}
    for problem in spec.PROBLEMS:
        namespace = {}
        exec(helper_src, namespace)
        exec(problem['solution'], namespace)
        func = namespace[problem['func']]
        call = eval(problem.get('call') or 'lambda f, *args: f(*args)', namespace)
        for args, expected in problem['examples']:
            got = call(func, *copy.deepcopy(args))
            assert _normalize(got) == _normalize(expected), (problem['id'], args, got, expected)
        hidden_inputs = problem['gen'](random.Random(problem['seed']))
        hashes = [_digest(call(func, *copy.deepcopy(args))) for args in hidden_inputs]
        hidden_meta[problem['id']] = hashes
        print(f"  {problem['id']}: 예제 {len(problem['examples'])}개, 채점 {len(hashes)}개 검증 완료")

    # ---------- 채점 도구 셀 ----------
    setup_lines = ['#@title 채점 도구 준비 (이 셀은 실행만 하세요)', GRADER_SOURCE, '']
    setup_lines.append('# ---- 이 단원의 채점 데이터 ----')
    for problem in spec.PROBLEMS:
        setup_lines.append(inspect.getsource(problem['gen']))
    setup_lines.append('PROBLEMS = {')
    for problem in spec.PROBLEMS:
        call_src = problem.get('call') or 'lambda f, *args: f(*args)'
        setup_lines.append(f"    {problem['id']!r}: {{")
        setup_lines.append(f"        'title': {problem['title']!r},")
        setup_lines.append(f"        'call': {call_src},")
        setup_lines.append(f"        'time_limit': {problem.get('time_limit', 2)},")
        setup_lines.append(f"        'examples': {problem['examples']!r},")
        setup_lines.append(f"        'hidden': lambda: {problem['gen'].__name__}(random.Random({problem['seed']})),")
        setup_lines.append(f"        'hidden_hashes': {hidden_meta[problem['id']]!r},")
        setup_lines.append('    },')
    setup_lines.append('}')
    setup_lines.append('QUIZ_HASHES = {' + ', '.join(
        f'{number}: {quiz_hash(number, item["answer"])!r}' for number, item in enumerate(spec.QUIZ, 1)) + '}')
    setup_lines.append("print('채점 도구 준비 완료: 문제', len(PROBLEMS), '개, 퀴즈', len(QUIZ_HASHES), '문항')")
    setup_source = '\n'.join(setup_lines)

    for solution_mode in (False, True):
        cells = []
        nb_path = (f'notebooks/solutions/{part["slug"]}_solution.ipynb' if solution_mode
                   else f'notebooks/{part["slug"]}_practice.ipynb')
        title = f'# Part {part["no"]}. {part["title"]} - ' + ('모범 답안 (교사용)' if solution_mode else '실습 노트북')
        intro = [title, '', colab_badge(nb_path), '',
                 f'본문: [Part {part["no"]} 학습 자료](https://github.com/{REPO}/blob/{BRANCH}/{part["page"]})', '',
                 '사용 방법', '',
                 '1. 맨 위 **채점 도구 준비** 셀을 먼저 실행합니다. (Colab: 셀 왼쪽 실행 버튼 또는 Shift+Enter)',
                 '2. 퀴즈 답을 입력하고 채점 셀을 실행합니다.',
                 '3. 각 문제의 함수 안을 완성한 뒤, 바로 아래 채점 셀을 실행합니다.',
                 '4. **예제**는 문제에 적힌 입출력이고, **채점**은 답이 숨겨진 추가 테스트입니다. 둘 다 통과해야 정답입니다.',
                 '5. 마지막 셀의 `show_score()`로 전체 결과를 확인합니다.']
        if solution_mode:
            intro += ['', '> 이 노트북은 교사용 모범 답안입니다. 학생에게는 `notebooks/` 폴더의 실습 노트북을 배포하세요.']
        cells.append(new_markdown_cell('\n'.join(intro)))
        setup_cell = new_code_cell(setup_source)
        setup_cell.metadata['cellView'] = 'form'
        cells.append(setup_cell)
        if helper_src:
            cells.append(new_markdown_cell('## 도움 코드\n\n문제에서 사용하는 클래스와 함수입니다. 먼저 실행해 두세요.'))
            cells.append(new_code_cell(helper_src))
        cells.append(new_markdown_cell('## 핵심 정리\n\n' + spec.RECAP.strip()))

        # 퀴즈
        quiz_md = ['## 확인 퀴즈', '', '각 문항의 답(A, B, C, D 중 하나)을 아래 코드 셀의 따옴표 안에 적고 실행하세요.', '']
        for number, item in enumerate(spec.QUIZ, 1):
            quiz_md.append(f'**{number}.** {item["q"]}')
            quiz_md.append('')
            for label, option in zip('ABCD', item['options']):
                quiz_md.append(f'- {label}. {option}')
            quiz_md.append('')
        cells.append(new_markdown_cell('\n'.join(quiz_md)))
        if solution_mode:
            answer_line = ', '.join(f"{number}: '{item['answer']}'" for number, item in enumerate(spec.QUIZ, 1))
        else:
            answer_line = ', '.join(f"{number}: ''" for number in range(1, len(spec.QUIZ) + 1))
        cells.append(new_code_cell(f'quiz_answers = {{{answer_line}}}\ncheck_quiz(quiz_answers)'))
        if solution_mode:
            explain = ['### 퀴즈 해설', '']
            for number, item in enumerate(spec.QUIZ, 1):
                explain.append(f'{number}. 정답 {item["answer"]} - {item["explain"]}')
            cells.append(new_markdown_cell('\n'.join(explain)))

        # 코딩 문제
        cells.append(new_markdown_cell('## 코딩 테스트'))
        for problem in spec.PROBLEMS:
            header = [f'### [{problem["id"]}] {problem["title"]}  (난이도: {problem["level"]})', '']
            if problem.get('source'):
                header += [f'관련 문제: {problem["source"]}', '']
            header.append(problem['statement'].strip())
            header += ['', '**예제**', '', '| 입력 | 출력 |', '|---|---|']
            for args, expected in problem['examples']:
                shown = ', '.join(repr(arg) for arg in args)
                header.append(f'| `{shown}` | `{expected!r}` |')
            header += ['', f'시간 제한: 테스트 하나당 {problem.get("time_limit", 2)}초']
            cells.append(new_markdown_cell('\n'.join(header)))
            cells.append(new_code_cell(problem['solution'].strip() if solution_mode else problem['stub'].strip()))
            cells.append(new_code_cell(f"check({problem['id']!r}, {problem['func']})"))
            if solution_mode:
                cells.append(new_markdown_cell('**풀이 설명**\n\n' + problem['explanation'].strip()))
        cells.append(new_markdown_cell('## 전체 결과'))
        cells.append(new_code_cell('show_score()'))

        notebook = new_notebook(cells=cells)
        notebook.metadata['kernelspec'] = {'name': 'python3', 'display_name': 'Python 3', 'language': 'python'}
        notebook.metadata['language_info'] = {'name': 'python'}
        notebook.metadata['colab'] = {'provenance': [], 'toc_visible': True}
        out_path = ROOT / nb_path
        out_path.parent.mkdir(parents=True, exist_ok=True)
        nbformat.write(notebook, out_path)
        print('  저장:', nb_path)


if __name__ == '__main__':
    targets = sys.argv[1:] or sorted(path.stem for path in (ROOT / 'tools' / 'problem_specs').glob('part*.py'))
    for name in targets:
        print(f'[{name}]')
        build_part(name)
