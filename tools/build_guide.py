"""SETUP_GUIDE.md 를 브라우저에서 보기 좋은 SETUP_GUIDE.html 로 바꾼다.

사용법: python tools/build_guide.py   (markdown 패키지 필요: pip install markdown)
"""
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "SETUP_GUIDE.md"
TARGET = ROOT / "SETUP_GUIDE.html"

STYLE = """
  .guide { max-width: 920px; margin: 0 auto; padding: 26px 28px 60px; }
  .guide h2 { font-size: 21px; margin: 34px 0 12px; padding: 12px 16px; border-radius: 12px; color: #fff;
              background: linear-gradient(120deg, #4f46e5, #7c3aed); }
  .guide p, .guide li { font-size: 15.5px; line-height: 1.8; }
  .guide ol, .guide ul { padding-left: 24px; }
  .guide li { margin: 4px 0; }
  .guide li::marker { color: #4f46e5; font-weight: 800; }
  .guide code { font-family: var(--mono); background: #eef2ff; color: #3730a3; padding: 1px 6px; border-radius: 6px; font-size: 14px; }
  .guide pre { background: #0f172a; color: #e2e8f0; padding: 14px 16px; border-radius: 12px; overflow-x: auto; }
  .guide pre code { background: none; color: inherit; padding: 0; }
  .guide strong { color: #312e81; }
  .guide table { border-collapse: separate; border-spacing: 0; width: 100%; background: #fff; border: 1px solid var(--line);
                 border-radius: 12px; overflow: hidden; box-shadow: var(--shadow); font-size: 14.5px; }
  .guide th, .guide td { padding: 10px 14px; border-bottom: 1px solid var(--line); text-align: left; vertical-align: top; }
  .guide th { background: #f8fafc; color: var(--muted); }
  .guide tr:last-child td { border-bottom: none; }
  .guide a { color: #4f46e5; word-break: break-all; }
"""


def main():
    text = SOURCE.read_text(encoding="utf-8")
    title_line, body_md = text.split("\n", 1)
    title = title_line.lstrip("# ").strip()
    body_html = markdown.markdown(body_md, extensions=["tables", "fenced_code"])
    html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="stylesheet" href="visualizer/assets/viz.css">
<style>{STYLE}</style>
</head>
<body>
<header class="top hub-hero">
  <div class="hero">
    <span class="chip">저자용 안내</span>
    <h1>{title}</h1>
    <p class="lead">이 문서는 SETUP_GUIDE.md 에서 자동으로 만들어졌습니다. 내용을 고칠 때는 SETUP_GUIDE.md 를 고친 뒤 python tools/build_guide.py 를 실행하세요.</p>
  </div>
</header>
<main class="guide">
{body_html}
</main>
<footer>파이썬으로 배우는 자료구조와 알고리즘 이야기</footer>
</body>
</html>
"""
    TARGET.write_text(html, encoding="utf-8")
    print("만들었습니다:", TARGET.name)


if __name__ == "__main__":
    main()
