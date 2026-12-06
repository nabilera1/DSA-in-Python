"""
각 단원의 '이야기' 삽화를 SVG 로 그리고 PNG 로 변환한다. (교사용)
실행: python tools/make_illustrations.py      (cairosvg 필요: pip install cairosvg)
실존 인물의 얼굴은 그리지 않고, 일화의 장면과 아이디어만 단순한 선화로 표현한다.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'assets' / 'illustrations'
INK, PAPER, ACCENT, SOFT, RED = '#1f2328', '#fbfaf6', '#2557d6', '#dfe6f7', '#c0392b'
FONT = "font-family='Noto Sans CJK KR, Noto Sans KR, Malgun Gothic, sans-serif'"
W, H = 800, 360


def frame(body: str, caption: str) -> str:
    return (f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>"
            f"<rect width='{W}' height='{H}' fill='{PAPER}'/>"
            f"<rect x='8' y='8' width='{W - 16}' height='{H - 16}' fill='none' stroke='{INK}' stroke-width='1.5' rx='10'/>"
            f"{body}"
            f"<text x='{W / 2}' y='{H - 24}' text-anchor='middle' font-size='16' fill='{INK}' {FONT}>{caption}</text></svg>")


def text(x, y, content, size=14, color=INK, anchor='middle', weight='normal'):
    return f"<text x='{x}' y='{y}' text-anchor='{anchor}' font-size='{size}' font-weight='{weight}' fill='{color}' {FONT}>{content}</text>"


def node(x, y, label, fill='#fff', stroke=INK, color=INK, radius=18):
    return (f"<circle cx='{x}' cy='{y}' r='{radius}' fill='{fill}' stroke='{stroke}' stroke-width='2'/>"
            + text(x, y + 5, label, 14, color, weight='bold'))


def line(x1, y1, x2, y2, color=INK, width=2, extra=''):
    return f"<line x1='{x1}' y1='{y1}' x2='{x2}' y2='{y2}' stroke='{color}' stroke-width='{width}' {extra}/>"


def arrow_defs():
    return (f"<defs><marker id='a' viewBox='0 0 10 10' refX='9' refY='5' markerWidth='7' markerHeight='7' orient='auto'>"
            f"<path d='M0 0 L10 5 L0 10z' fill='{INK}'/></marker></defs>")


def preface():
    body = []
    body.append(f"<rect x='250' y='210' width='300' height='14' fill='{INK}'/>")                 # 책상
    body.append(line(270, 224, 270, 300) + line(530, 224, 530, 300))
    body.append(f"<rect x='450' y='150' width='100' height='60' fill='#fff' stroke='{INK}' stroke-width='2' rx='4'/>")
    body.append(text(500, 186, 'def solve():', 11, ACCENT))
    for x in [290, 350, 410]:                                     # 팀원 세 명(단순 기호)
        body.append(f"<circle cx='{x}' cy='160' r='16' fill='#fff' stroke='{INK}' stroke-width='2'/>")
        body.append(f"<path d='M{x - 24} 210 Q{x} 170 {x + 24} 210' fill='#fff' stroke='{INK}' stroke-width='2'/>")
    colors = ['#e05d5d', '#e8a33d', '#4f9d69', '#4a78d0', '#8e63c7']
    for index, (x, letter) in enumerate(zip([130, 190, 610, 670, 720], 'ABCDE')):              # 풍선
        y = 90 + (index % 2) * 30
        body.append(f"<ellipse cx='{x}' cy='{y}' rx='24' ry='30' fill='{colors[index]}' opacity='.85'/>")
        body.append(text(x, y + 6, letter, 18, '#fff', weight='bold'))
        body.append(f"<path d='M{x} {y + 30} q-8 30 4 60 t-2 50' stroke='{INK}' fill='none' stroke-width='1'/>")
    body.append(text(400, 60, 'ICPC: 3명이 한 팀, 컴퓨터는 1대, 5시간', 18, INK, weight='bold'))
    return frame(''.join(body), '문제를 하나 풀 때마다 팀 자리에 그 문제 색깔의 풍선이 올라간다.')


def part01():
    body = [text(400, 52, '하노이 탑: 원판 n개를 옮기는 최소 횟수 = 2^n - 1', 18, INK, weight='bold')]
    for peg, x in enumerate([180, 400, 620]):
        body.append(f"<rect x='{x - 4}' y='90' width='8' height='170' fill='{INK}'/>")
        body.append(f"<rect x='{x - 100}' y='260' width='200' height='8' fill='{INK}'/>")
        body.append(text(x, 292, 'ABC'[peg], 16, INK, weight='bold'))
    for level, width in enumerate([180, 150, 120, 90, 60]):
        body.append(f"<rect x='{180 - width / 2}' y='{236 - level * 26}' width='{width}' height='22' rx='5' fill='{SOFT}' stroke='{INK}' stroke-width='1.5'/>")
    body.append(text(400, 80, '원판이 64개라면 18,446,744,073,709,551,615번', 15, ACCENT, weight='bold'))
    return frame(''.join(body), '1883년 에두아르 뤼카가 소개한 퍼즐. 순환으로 풀면 단 세 줄의 코드가 된다.')


def part02():
    body = [arrow_defs(), text(400, 52, '1956년, 첫 인공지능 프로그램을 위해 태어난 연결 리스트', 18, INK, weight='bold')]
    labels = ['P', 'implies', 'Q', 'None']
    for index, label in enumerate(labels[:3]):
        x = 110 + index * 210
        body.append(f"<rect x='{x}' y='130' width='110' height='50' fill='#fff' stroke='{INK}' stroke-width='2'/>")
        body.append(f"<rect x='{x + 110}' y='130' width='40' height='50' fill='{SOFT}' stroke='{INK}' stroke-width='2'/>")
        body.append(text(x + 55, 161, label, 16, INK, weight='bold'))
        body.append(f"<circle cx='{x + 130}' cy='155' r='4' fill='{INK}'/>")
        end = x + 210 if index < 2 else x + 178
        body.append(line(x + 130, 155, end, 155, INK, 2, "marker-end='url(#a)'"))
    body.append(text(745, 160, 'None', 14, INK, 'middle'))
    body.append(text(400, 230, '기호(SYMB) | 다음 칸 주소(LINK)', 15, ACCENT))
    body.append(text(400, 258, 'Newell, Shaw, Simon 의 IPL 언어 - Logic Theorist', 14, INK))
    return frame(''.join(body), '정리를 증명하는 프로그램은 길이를 미리 알 수 없는 식을 다뤄야 했다. 그래서 리스트를 이어 붙였다.')


def part03():
    body = [text(400, 52, 'Keller(켈러) = 지하 저장고', 18, INK, weight='bold')]
    for step in range(6):                                                    # 계단
        x, y = 140 + step * 40, 100 + step * 30
        body.append(f"<path d='M{x} {y} h40 v30' fill='none' stroke='{INK}' stroke-width='2'/>")
    body.append(text(220, 300, '마지막에 넣은 상자를 먼저 꺼낸다', 14, ACCENT))
    for level, label in enumerate(['3', '+', '4', '*', '2']):                  # 쌓인 상자
        y = 250 - level * 34
        fill = SOFT if level < 4 else ACCENT
        color = INK if level < 4 else '#fff'
        body.append(f"<rect x='520' y='{y}' width='120' height='30' fill='{fill}' stroke='{INK}' stroke-width='1.5' rx='3'/>")
        body.append(text(580, y + 21, label, 16, color, weight='bold'))
    body.append(text(680, 114, '&lt;- top', 15, ACCENT, 'start', 'bold'))
    body.append(line(510, 284, 650, 284, INK, 3))
    return frame(''.join(body), '1957년 바우어와 잠멜존은 수식을 번역하는 방법을 특허로 냈다. 그 핵심이 오늘날의 스택이다.')


def part04():
    body = [text(400, 48, '기말시험 대신 고른 기말 보고서 - 허프만 트리', 18, INK, weight='bold')]
    nodes = {'root': (400, 90, '100'), 'a': (250, 160, 'A:45'), 'n1': (550, 160, '55'), 'n2': (450, 230, '25'),
             'n3': (650, 230, '30'), 'b': (400, 290, 'B:12'), 'c': (500, 290, 'C:13'), 'd': (600, 290, 'D:16'), 'e': (700, 290, 'E:14')}
    edges = [('root', 'a', '0'), ('root', 'n1', '1'), ('n1', 'n2', '0'), ('n1', 'n3', '1'), ('n2', 'b', '0'), ('n2', 'c', '1'), ('n3', 'e', '0'), ('n3', 'd', '1')]
    for parent, child, bit in edges:
        x1, y1, _ = nodes[parent]
        x2, y2, _ = nodes[child]
        body.append(line(x1, y1, x2, y2, INK, 1.5))
        body.append(text((x1 + x2) / 2 - 10, (y1 + y2) / 2, bit, 13, ACCENT, weight='bold'))
    for key, (x, y, label) in nodes.items():
        body.append(node(x, y, label, '#fff' if ':' not in label else SOFT, radius=24 if ':' in label else 20))
    body.append(text(120, 250, 'A = 0', 15, INK, 'start'))
    body.append(text(120, 275, 'B = 100', 15, INK, 'start'))
    body.append(text(120, 300, 'D = 111', 15, INK, 'start'))
    return frame(''.join(body), '1951년 MIT 대학원생 허프만은 교수도 풀지 못한 최적 부호 문제를 이 트리로 해결했다.')


def part05():
    body = [text(400, 52, '빨강과 검정, 두 가지 색으로 균형을 지키는 트리', 18, INK, weight='bold')]
    nodes = {'m': (400, 100, '13', INK), 'l': (260, 170, '8', RED), 'r': (540, 170, '17', RED), 'll': (190, 240, '1', INK),
             'lr': (330, 240, '11', INK), 'rl': (470, 240, '15', INK), 'rr': (610, 240, '25', INK)}
    for parent, child in [('m', 'l'), ('m', 'r'), ('l', 'll'), ('l', 'lr'), ('r', 'rl'), ('r', 'rr')]:
        body.append(line(*nodes[parent][:2], *nodes[child][:2], INK, 2))
    for x, y, label, color in nodes.values():
        body.append(node(x, y, label, color, color, '#fff', 20))
    body.append(text(400, 290, '루트에서 모든 빈자리까지 지나는 검정 노드 수가 같다', 14, ACCENT))
    return frame(''.join(body), '1978년 기바스와 세지윅. 그날 쓸 수 있던 펜(또는 컬러 프린터)의 색이 이름이 되었다고 한다.')


def part06():
    body = [text(400, 52, '정보를 양동이(bucket)에 나누어 담으면 찾기가 빨라진다', 18, INK, weight='bold')]
    keys = {0: ['13', '26'], 2: ['2'], 3: ['55'], 5: ['18'], 9: ['22', '35'], 11: ['37', '50', '63'], 12: ['25']}
    for index in range(13):
        x = 70 + index * 52
        body.append(f"<path d='M{x} 120 l6 120 h32 l6 -120' fill='{SOFT}' stroke='{INK}' stroke-width='1.5'/>")
        body.append(text(x + 22, 262, index, 13, INK))
        for depth, key in enumerate(keys.get(index, [])):
            body.append(f"<rect x='{x + 6}' y='{210 - depth * 30}' width='32' height='24' fill='#fff' stroke='{ACCENT}' rx='3'/>")
            body.append(text(x + 22, 227 - depth * 30, key, 11, ACCENT, weight='bold'))
    body.append(text(400, 100, 'key % 13 번 양동이', 14, ACCENT))
    return frame(''.join(body), '1953년 IBM 의 룬(H. P. Luhn)은 사내 메모에서 이 아이디어를 제안했다. 해시 테이블과 체이닝의 시작이다.')


def part07():
    body = [arrow_defs(), text(400, 52, '사전을 빨리 찾으려면 먼저 단어를 정렬해야 했다', 18, INK, weight='bold')]
    words = ['moon', 'bread', 'river', 'apple', 'tree', 'cat']
    pivot_x = 400
    body.append(f"<rect x='{pivot_x - 45}' y='90' width='90' height='36' fill='{ACCENT}' rx='5'/>")
    body.append(text(pivot_x, 114, 'moon', 16, '#fff', weight='bold'))
    body.append(text(pivot_x, 80, '피벗', 13, ACCENT))
    for index, word in enumerate(['bread', 'apple', 'cat']):
        body.append(f"<rect x='{120 + index * 0}' y='{160 + index * 40}' width='110' height='32' fill='{SOFT}' stroke='{INK}' rx='5'/>")
        body.append(text(175, 182 + index * 40, word, 15, INK))
    for index, word in enumerate(['river', 'tree']):
        body.append(f"<rect x='570' y='{160 + index * 40}' width='110' height='32' fill='#fff' stroke='{INK}' rx='5'/>")
        body.append(text(625, 182 + index * 40, word, 15, INK))
    body.append(line(360, 130, 240, 165, INK, 1.5, "marker-end='url(#a)'"))
    body.append(line(440, 130, 565, 165, INK, 1.5, "marker-end='url(#a)'"))
    body.append(text(175, 300, '피벗보다 앞', 13, INK))
    body.append(text(625, 300, '피벗보다 뒤', 13, INK))
    return frame(''.join(body), '1959년 모스크바에서 기계 번역을 연구하던 호어가 고안한 퀵 정렬. 2026년 3월 그는 92세로 세상을 떠났다.')


def part08():
    body = [arrow_defs(), text(400, 48, "'로테르담에서 흐로닝언까지 가장 짧은 길은?'", 18, INK, weight='bold')]
    body.append(f"<ellipse cx='170' cy='250' rx='90' ry='18' fill='{SOFT}' stroke='{INK}' stroke-width='2'/>")   # 탁자
    body.append(line(170, 268, 170, 320, INK, 3))
    body.append(f"<path d='M140 210 h40 v28 q-20 12 -40 0z' fill='#fff' stroke='{INK}' stroke-width='2'/>")      # 컵
    body.append(f"<path d='M180 216 q14 6 0 16' fill='none' stroke='{INK}' stroke-width='2'/>")
    body.append(f"<path d='M150 200 q6 -12 0 -22 M165 200 q6 -12 0 -22' fill='none' stroke='{INK}' stroke-width='1.2'/>")
    body.append(text(170, 160, '카페 테라스, 20분', 14, ACCENT, weight='bold'))
    cities = {'Rotterdam': (380, 250), 'Utrecht': (470, 210), 'Amsterdam': (430, 130), 'Zwolle': (590, 160), 'Groningen': (690, 80), 'Arnhem': (580, 240)}
    roads = [('Rotterdam', 'Utrecht', 57), ('Rotterdam', 'Amsterdam', 78), ('Amsterdam', 'Utrecht', 45), ('Utrecht', 'Zwolle', 90),
             ('Amsterdam', 'Zwolle', 110), ('Zwolle', 'Groningen', 102), ('Utrecht', 'Arnhem', 64), ('Arnhem', 'Zwolle', 70)]
    best = {('Rotterdam', 'Utrecht'), ('Utrecht', 'Zwolle'), ('Zwolle', 'Groningen')}
    for first, second, weight in roads:
        (x1, y1), (x2, y2) = cities[first], cities[second]
        on = (first, second) in best
        body.append(line(x1, y1, x2, y2, ACCENT if on else '#9aa0a6', 3.5 if on else 1.5))
        body.append(text((x1 + x2) / 2, (y1 + y2) / 2 - 4, weight, 11, INK))
    for name, (x, y) in cities.items():
        body.append(f"<circle cx='{x}' cy='{y}' r='7' fill='{INK if name in ('Rotterdam', 'Groningen') else '#fff'}' stroke='{INK}' stroke-width='2'/>")
        dx, dy, anchor = {'Groningen': (12, 5, 'start'), 'Zwolle': (12, 18, 'start'), 'Rotterdam': (0, 24, 'middle'),
                          'Amsterdam': (0, -14, 'middle'), 'Utrecht': (0, 24, 'middle'), 'Arnhem': (0, 24, 'middle')}[name]
        body.append(text(x + dx, y + dy, name, 12, INK, anchor))
    return frame(''.join(body), '1956년 다익스트라는 종이와 연필 없이 머릿속으로 최단 경로 알고리즘을 설계했다. (거리는 설명용 예시)')


if __name__ == '__main__':
    import cairosvg
    OUT.mkdir(parents=True, exist_ok=True)
    for name, maker in [('preface_icpc', preface), ('part01_hanoi', part01), ('part02_ipl', part02), ('part03_keller', part03),
                        ('part04_huffman', part04), ('part05_redblack', part05), ('part06_luhn', part06),
                        ('part07_quicksort', part07), ('part08_dijkstra', part08)]:
        svg = maker()
        (OUT / f'{name}.svg').write_text(svg, encoding='utf-8')
        cairosvg.svg2png(bytestring=svg.encode('utf-8'), write_to=str(OUT / f'{name}.png'), output_width=W * 2)
        print('저장:', name)
