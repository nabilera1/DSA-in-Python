"""
본문 페이지(pages/*.md)의 자동 생성 구역을 채운다. (교사용)

페이지 안의 아래 표시 사이 내용이 매번 새로 만들어진다.
  <!-- AUTO:LINKS part01 -->      ...  <!-- /AUTO -->   소스코드, 노트북, 시각화, 활동지 링크 표
  <!-- AUTO:CODING P1-1 P1-2 -->  ...  <!-- /AUTO -->   코딩 테스트 문제 + 모범 답안(접기)
또한 downloads/ 폴더에 Part별 소스코드 압축 파일을 만든다.

실행: python tools/build_pages.py
"""
import ast
import importlib
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'tools'))
REPO = 'nabilera1/DSA-in-Python'
BRANCH = 'main'
BLOB = f'https://github.com/{REPO}/blob/{BRANCH}'
RAW = f'https://raw.githubusercontent.com/{REPO}/{BRANCH}'
PAGES_SITE = 'https://nabilera1.github.io/DSA-in-Python'
COLAB = f'https://colab.research.google.com/github/{REPO}/blob/{BRANCH}'

PARTS = {
    'part01': ('part01_basics', 'recursion.html', '02-1-part01-worksheet.md', '02-2-part01-exam.md'),
    'part02': ('part02_linked_list', 'linked-list.html', '03-1-part02-worksheet.md', '03-2-part02-exam.md'),
    'part03': ('part03_stack_queue', 'stack-queue.html', '04-1-part03-worksheet.md', '04-2-part03-exam.md'),
    'part04': ('part04_tree', 'tree.html', '05-1-part04-worksheet.md', '05-2-part04-exam.md'),
    'part05': ('part05_search_tree', 'bst-avl.html', '06-1-part05-worksheet.md', '06-2-part05-exam.md'),
    'part06': ('part06_hash', 'hashing.html', '07-1-part06-worksheet.md', '07-2-part06-exam.md'),
    'part07': ('part07_sort', 'sorting.html', '08-1-part07-worksheet.md', '08-2-part07-exam.md'),
    'part08': ('part08_graph', 'graph.html', '09-1-part08-worksheet.md', '09-2-part08-exam.md'),
}
EXTRA_VIZ = {'part04': [('heap.html', '이진 힙')]}


def first_line(path: Path) -> str:
    doc = ast.get_docstring(ast.parse(path.read_text(encoding='utf-8'))) or ''
    lines = [line.strip() for line in doc.splitlines() if line.strip()]
    return lines[0] if lines else path.stem


def links_block(part: str) -> str:
    slug, viz, worksheet, exam = PARTS[part]
    folder = ROOT / 'code' / slug
    rows = ['| 파일 | 내용 | 보기 | 내려받기 |', '|---|---|---|---|']
    for path in sorted(folder.glob('*.py'), key=lambda item: (not re.match(r'p\d', item.name), item.name)):
        rel = f'code/{slug}/{path.name}'
        title = first_line(path).replace('|', '/')
        rows.append(f'| `{path.name}` | {title} | [GitHub]({BLOB}/{rel}) | [원본 파일]({RAW}/{rel}) |')
    viz_links = [f'[{viz}]({PAGES_SITE}/visualizer/{viz})'] + [f'[{name}]({PAGES_SITE}/visualizer/{file})' for file, name in EXTRA_VIZ.get(part, [])]
    lines = [
        '| 학습 자료 | 바로 가기 |', '|---|---|',
        f'| 실습 노트북 (자동 채점) | [Colab 에서 열기]({COLAB}/notebooks/{slug}_practice.ipynb) / [GitHub]({BLOB}/notebooks/{slug}_practice.ipynb) |',
        f'| 단계별 시각화 | {" / ".join(viz_links)} |',
        f'| 학생 활동지 | [활동지]({worksheet}) |',
        f'| 예상 시험 문제 | [난이도별 문제]({exam}) |',
        f'| 이 단원 소스코드 전체 (zip) | [{slug}_code.zip]({BLOB}/downloads/{slug}_code.zip) |',
        '', '**이 단원의 소스코드**', '', *rows,
        '', '> 내려받기: "원본 파일"을 연 뒤 다른 이름으로 저장하거나, zip 파일을 받는다. 모든 코드는 `python 파일명.py`로 바로 실행된다.',
    ]
    return '\n'.join(lines)


def coding_block(problem_ids: list) -> str:
    out = []
    for problem_id in problem_ids:
        part_no = int(problem_id[1:].split('-')[0])
        spec = importlib.import_module(f'problem_specs.part{part_no:02d}')
        problem = next(item for item in spec.PROBLEMS if item['id'] == problem_id)
        slug = spec.PART['slug']
        out += [f'#### [{problem_id}] {problem["title"]} (난이도: {problem["level"]})', '']
        if problem.get('source'):
            out += [f'관련 문제: {problem["source"]}', '']
        out += [problem['statement'].strip(), '', '| 입력 | 출력 |', '|---|---|']
        for args, expected in problem['examples']:
            shown = ', '.join(repr(arg) for arg in args).replace('|', '\\|')
            out.append(f'| `{shown}` | `{expected!r}` |')
        out += ['', f'자동 채점: [Colab 실습 노트북]({COLAB}/notebooks/{slug}_practice.ipynb)에서 `{problem_id}` 문제를 풀고 채점 셀을 실행한다.', '',
                '<details>', '<summary>모범 답안과 풀이 보기</summary>', '', '```python', problem['solution'].strip(), '```', '',
                problem['explanation'].strip(), '', '</details>', '']
    return '\n'.join(out).strip()


def fill(text: str) -> str:
    pattern = re.compile(r'<!-- AUTO:(\w+)([^>]*)-->.*?<!-- /AUTO -->', re.S)

    def replace(match):
        kind, args = match.group(1), match.group(2).split()
        body = links_block(args[0]) if kind == 'LINKS' else coding_block(args)
        return f'<!-- AUTO:{kind} {" ".join(args)} -->\n{body}\n<!-- /AUTO -->'
    return pattern.sub(replace, text)


def make_zips():
    out = ROOT / 'downloads'
    out.mkdir(exist_ok=True)
    for slug, *_ in PARTS.values():
        with zipfile.ZipFile(out / f'{slug}_code.zip', 'w', zipfile.ZIP_DEFLATED) as archive:
            for path in sorted((ROOT / 'code' / slug).glob('*.py')):
                archive.write(path, f'{slug}/{path.name}')
    with zipfile.ZipFile(out / 'all_code.zip', 'w', zipfile.ZIP_DEFLATED) as archive:
        for path in sorted((ROOT / 'code').rglob('*.py')):
            archive.write(path, f'code/{path.relative_to(ROOT / "code")}')
    print('압축 파일 생성 완료')


if __name__ == '__main__':
    for page in sorted((ROOT / 'pages').glob('*.md')):
        original = page.read_text(encoding='utf-8')
        updated = fill(original)
        if updated != original:
            page.write_text(updated, encoding='utf-8')
            print('갱신:', page.name)
    make_zips()
