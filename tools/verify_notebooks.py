"""노트북을 실제로 실행해 보는 검증 도구 (교사용)
- 해답 노트북: 모든 문제 '정답', 퀴즈 만점이어야 한다.
- 실습 노트북: 빈 함수 상태에서도 오류 없이 끝까지 실행되어야 한다.
실행: python tools/verify_notebooks.py
"""
import sys
from pathlib import Path
import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parent.parent
ok = True
for path in sorted((ROOT / 'notebooks').rglob('*.ipynb')):
    notebook = nbformat.read(path, as_version=4)
    NotebookClient(notebook, timeout=600, kernel_name='python3').execute()
    text = '\n'.join(out.get('text', '') for cell in notebook.cells if cell.cell_type == 'code'
                     for out in cell.get('outputs', []))
    errors = [out for cell in notebook.cells if cell.cell_type == 'code' for out in cell.get('outputs', [])
              if out.get('output_type') == 'error']
    if 'solution' in path.name:
        good = text.count('->  정답') == text.count('결과: 예제') and '다시 도전' not in text and ' X' not in text
    else:
        good = '채점 도구 준비 완료' in text
    good = good and not errors
    ok &= good
    print(('정상 ' if good else '문제 ') + str(path.relative_to(ROOT)), f"(정답 {text.count('->  정답')}개)")
sys.exit(0 if ok else 1)
