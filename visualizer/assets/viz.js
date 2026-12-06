/* 파이썬으로 배우는 자료구조와 알고리즘 이야기 - 시각화 공통 도구
 * - Player: 단계(step) 배열을 받아 이전/다음/재생/속도 조절을 제공한다.
 *   step = { state: 화면 상태(객체), line: 강조할 코드 줄 번호(0부터, 배열 가능), msg: 설명 문장(HTML) }
 * - S: SVG 를 그리는 작은 도우미 함수 모음
 */
const SVGNS = 'http://www.w3.org/2000/svg';

const S = {
  el(tag, attrs = {}, parent = null, text = null) {
    const node = document.createElementNS(SVGNS, tag);
    for (const [key, value] of Object.entries(attrs)) {
      if (value !== undefined && value !== null) node.setAttribute(key, value);
    }
    if (text !== null) node.textContent = text;
    if (parent) parent.appendChild(node);
    return node;
  },
  clear(svg) {
    while (svg.firstChild) svg.removeChild(svg.firstChild);
    const defs = S.el('defs', {}, svg);
    for (const [id, color] of [['arrow', '#64748b'], ['arrow-on', '#4f46e5'], ['arrow-bad', '#e11d48'], ['arrow-done', '#059669']]) {
      const marker = S.el('marker', { id, viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 7, markerHeight: 7, orient: 'auto-start-reverse' }, defs);
      S.el('path', { d: 'M 0 0 L 10 5 L 0 10 z', fill: color }, marker);
    }
    return svg;
  },
  /** 원 모양 노드 */
  node(parent, x, y, label, cls = '', radius = 20, sub = null) {
    const group = S.el('g', { class: cls }, parent);
    S.el('circle', { cx: x, cy: y, r: radius, class: 'n-circle' }, group);
    S.el('text', { x, y, class: 'n-label' }, group, String(label));
    if (sub !== null) S.el('text', { x, y: y + radius + 14, class: 'n-sub' }, group, String(sub));
    return group;
  },
  /** 사각형 칸 */
  box(parent, x, y, width, height, label, cls = '') {
    const group = S.el('g', { class: cls }, parent);
    S.el('rect', { x, y, width, height, class: 'box' }, group);
    S.el('text', { x: x + width / 2, y: y + height / 2, class: 'box-label' }, group, label === null || label === undefined ? '' : String(label));
    return group;
  },
  /** 두 점을 잇는 선. 원 반지름만큼 양 끝을 줄일 수 있다 */
  line(parent, x1, y1, x2, y2, cls = 'edge', shrink = 0, arrow = null) {
    const dx = x2 - x1, dy = y2 - y1;
    const len = Math.hypot(dx, dy) || 1;
    const ux = dx / len, uy = dy / len;
    const attrs = { x1: x1 + ux * shrink, y1: y1 + uy * shrink, x2: x2 - ux * shrink, y2: y2 - uy * shrink, class: cls };
    if (arrow) attrs['marker-end'] = `url(#${arrow})`;
    return S.el('line', attrs, parent);
  },
  /** 곡선 화살표 (가는 길과 오는 길을 구분할 때) */
  curve(parent, x1, y1, x2, y2, bend, cls = 'edge', shrink = 0, arrow = 'arrow') {
    const mx = (x1 + x2) / 2, my = (y1 + y2) / 2;
    const dx = x2 - x1, dy = y2 - y1;
    const len = Math.hypot(dx, dy) || 1;
    const cx = mx - dy / len * bend, cy = my + dx / len * bend;
    const sx = x1 + (cx - x1) / Math.hypot(cx - x1, cy - y1) * shrink;
    const sy = y1 + (cy - y1) / Math.hypot(cx - x1, cy - y1) * shrink;
    const ex = x2 + (cx - x2) / Math.hypot(cx - x2, cy - y2) * shrink;
    const ey = y2 + (cy - y2) / Math.hypot(cx - x2, cy - y2) * shrink;
    const attrs = { d: `M ${sx} ${sy} Q ${cx} ${cy} ${ex} ${ey}`, class: cls };
    if (arrow) attrs['marker-end'] = `url(#${arrow})`;
    return S.el('path', attrs, parent);
  },
  text(parent, x, y, content, cls = 'caption', extra = {}) {
    return S.el('text', Object.assign({ x, y, class: cls }, extra), parent, String(content));
  },
};

/** 깊은 복사 (단계마다 상태를 저장하기 위해) */
function snap(value) { return JSON.parse(JSON.stringify(value)); }

/** 쉼표나 공백으로 구분된 정수 목록 읽기 */
function parseInts(text, limit = 40) {
  const numbers = String(text).split(/[\s,]+/).filter(Boolean).map(Number).filter(Number.isFinite).map(Math.trunc);
  return numbers.slice(0, limit);
}

/** 무작위 정수 목록 */
function randomInts(count, low, high) {
  return Array.from({ length: count }, () => low + Math.floor(Math.random() * (high - low + 1)));
}

class Player {
  /**
   * options.controls: 버튼을 넣을 요소, options.code: 코드 <pre> 요소, options.status: 설명 요소
   * options.codeLines: 의사 코드(파이썬) 줄 배열, options.render: (state) => void
   */
  constructor(options) {
    Object.assign(this, options);
    this.steps = [];
    this.index = 0;
    this.timer = null;
    this.delay = 700;
    this.buildControls();
    if (this.codeLines) this.setCode(this.codeLines);
    document.addEventListener('keydown', (event) => {
      if (['INPUT', 'SELECT', 'TEXTAREA'].includes(document.activeElement.tagName)) return;
      if (event.key === 'ArrowRight') { this.next(); event.preventDefault(); }
      if (event.key === 'ArrowLeft') { this.prev(); event.preventDefault(); }
      if (event.key === ' ') { this.toggle(); event.preventDefault(); }
    });
  }
  buildControls() {
    const box = this.controls;
    box.classList.add('controls');
    box.innerHTML = '';
    const make = (label, handler, title) => {
      const button = document.createElement('button');
      button.textContent = label;
      button.title = title;
      button.addEventListener('click', handler);
      box.appendChild(button);
      return button;
    };
    this.btnFirst = make('처음', () => this.go(0), '첫 단계로');
    this.btnPrev = make('이전', () => this.prev(), '이전 단계 (왼쪽 화살표)');
    this.btnPlay = make('재생', () => this.toggle(), '자동 재생 / 일시정지 (스페이스)');
    this.btnPlay.classList.add('primary');
    this.btnNext = make('다음', () => this.next(), '다음 단계 (오른쪽 화살표)');
    this.btnLast = make('끝', () => this.go(this.steps.length - 1), '마지막 단계로');
    const speedLabel = document.createElement('label');
    speedLabel.textContent = '속도';
    speedLabel.style.fontSize = '13px';
    speedLabel.style.color = 'var(--muted)';
    const speed = document.createElement('input');
    speed.type = 'range'; speed.min = 1; speed.max = 10; speed.value = 5;
    speed.addEventListener('input', () => { this.delay = 1500 / Number(speed.value); });
    speedLabel.appendChild(speed);
    box.appendChild(speedLabel);
    this.counter = document.createElement('span');
    this.counter.className = 'count';
    box.appendChild(this.counter);
    // 진행 막대: 눌러서 원하는 단계로 바로 이동할 수 있다
    this.progress = document.createElement('div');
    this.progress.className = 'progress';
    this.progress.title = '눌러서 원하는 단계로 이동';
    this.progressFill = document.createElement('i');
    this.progress.appendChild(this.progressFill);
    this.progress.addEventListener('click', (event) => {
      const rect = this.progress.getBoundingClientRect();
      const ratio = (event.clientX - rect.left) / rect.width;
      this.go(Math.round(ratio * (this.steps.length - 1)));
    });
    box.appendChild(this.progress);
  }
  setCode(lines) {
    this.codeLines = lines;
    if (!this.code) return;
    this.code.innerHTML = '';
    lines.forEach((line) => {
      const span = document.createElement('span');
      span.textContent = line.length ? line : ' ';
      this.code.appendChild(span);
    });
  }
  load(steps, keepIndex = false) {
    this.stop();
    this.steps = steps.length ? steps : [{ state: {}, line: -1, msg: '' }];
    this.index = keepIndex ? Math.min(this.index, this.steps.length - 1) : 0;
    this.show();
  }
  /** 이미 계산된 마지막 상태에서 이어서 단계를 붙일 때 */
  current() { return this.steps[this.index]; }
  show() {
    const step = this.steps[this.index];
    this.render(step.state);
    if (this.status) this.status.innerHTML = step.msg || '';
    if (this.code) {
      const lines = Array.isArray(step.line) ? step.line : [step.line];
      [...this.code.children].forEach((span, number) => span.classList.toggle('hl', lines.includes(number)));
    }
    this.counter.textContent = `${this.index + 1} / ${this.steps.length} 단계`;
    const ratio = this.steps.length > 1 ? this.index / (this.steps.length - 1) : 1;
    this.progressFill.style.width = `${(ratio * 100).toFixed(1)}%`;
    this.btnPrev.disabled = this.btnFirst.disabled = this.index === 0;
    this.btnNext.disabled = this.btnLast.disabled = this.index === this.steps.length - 1;
  }
  go(index) { this.index = Math.max(0, Math.min(index, this.steps.length - 1)); this.show(); }
  next() { if (this.index < this.steps.length - 1) { this.index += 1; this.show(); } else this.stop(); }
  prev() { if (this.index > 0) { this.index -= 1; this.show(); } }
  toggle() { this.timer ? this.stop() : this.play(); }
  play() {
    if (this.index === this.steps.length - 1) this.go(0);
    this.btnPlay.textContent = '일시정지';
    const tick = () => {
      if (this.index >= this.steps.length - 1) { this.stop(); return; }
      this.next();
      this.timer = setTimeout(tick, this.delay);
    };
    this.timer = setTimeout(tick, this.delay);
  }
  stop() {
    clearTimeout(this.timer);
    this.timer = null;
    if (this.btnPlay) this.btnPlay.textContent = '재생';
  }
}

/* ---------------- 공통 머리말, 길잡이, 바닥글 ---------------- */

/** 시각화 화면 목록: 위쪽 메뉴와 목록 페이지가 함께 쓴다 */
const VIZ_PAGES = [
  { file: 'recursion.html', short: '순환', part: 1 },
  { file: 'linked-list.html', short: '연결 리스트', part: 2 },
  { file: 'stack-queue.html', short: '스택과 큐', part: 3 },
  { file: 'tree.html', short: '트리 순회', part: 4 },
  { file: 'heap.html', short: '힙', part: 4 },
  { file: 'bst-avl.html', short: 'BST와 AVL', part: 5 },
  { file: 'hashing.html', short: '해시', part: 6 },
  { file: 'sorting.html', short: '정렬', part: 7 },
  { file: 'graph.html', short: '그래프', part: 8 },
];

/** 단원별 색 (그라디언트 두 색과 연한 배경색) */
const PART_COLORS = {
  1: ['#4f46e5', '#7c3aed', '#eef2ff'],
  2: ['#0284c7', '#0891b2', '#e0f2fe'],
  3: ['#0d9488', '#059669', '#ccfbf1'],
  4: ['#16a34a', '#0d9488', '#dcfce7'],
  5: ['#ea580c', '#db2777', '#ffedd5'],
  6: ['#db2777', '#9333ea', '#fce7f3'],
  7: ['#7c3aed', '#4f46e5', '#ede9fe'],
  8: ['#dc2626', '#ea580c', '#fee2e2'],
};

/** 화면마다 맨 위에 보여 줄 한 줄 소개 */
const PAGE_LEADS = {
  'recursion.html': '함수가 자기 자신을 부를 때 호출 스택이 어떻게 쌓이고 풀리는지, 하노이 탑과 피보나치 호출 트리로 확인합니다.',
  'linked-list.html': '노드와 링크로 이어진 리스트에서 삽입, 삭제가 일어날 때 화살표(링크)가 어떤 순서로 바뀌는지 봅니다.',
  'stack-queue.html': '나중에 넣은 것이 먼저 나오는 스택, 먼저 넣은 것이 먼저 나오는 큐를 직접 넣고 빼 보며 비교합니다.',
  'tree.html': '같은 트리라도 방문 순서를 바꾸면 결과가 달라집니다. 전위, 중위, 후위, 레벨 순회를 따라가 봅니다.',
  'heap.html': '가장 작은(또는 큰) 값을 항상 맨 위에 두는 힙이 삽입과 삭제 때 위아래로 자리를 바꾸는 모습을 봅니다.',
  'bst-avl.html': '왼쪽은 작게, 오른쪽은 크게. 이진 탐색 트리와, 한쪽으로 치우치지 않게 회전하는 AVL 트리를 비교합니다.',
  'hashing.html': '키를 계산 한 번으로 칸에 바로 넣는 해시 테이블과, 칸이 겹칠 때(충돌) 해결하는 여러 방법을 봅니다.',
  'sorting.html': '7가지 정렬이 같은 데이터를 어떤 방식으로 정리하는지, 비교 횟수와 함께 나란히 비교합니다.',
  'graph.html': '정점과 간선으로 이루어진 그래프에서 탐색, 최소 신장 트리, 최단 경로가 한 단계씩 찾아지는 과정을 봅니다.',
};

function currentFile() {
  const name = location.pathname.split('/').pop();
  return name || 'index.html';
}

/** 단원 색을 화면 전체에 적용 */
function applyPartColor(part) {
  const colors = PART_COLORS[part] || PART_COLORS[1];
  const root = document.documentElement.style;
  root.setProperty('--part', colors[0]);
  root.setProperty('--part-2', colors[1]);
  root.setProperty('--part-soft', colors[2]);
}

/** 공통 머리말(제목, 단원 표시, 메뉴), 사용 방법 띠, 바닥글 */
function pageFrame(title, part) {
  document.title = `${title} - 파이썬으로 배우는 자료구조와 알고리즘 이야기`;
  const partNumber = Number((String(part).match(/\d+/) || [1])[0]);
  applyPartColor(partNumber);
  const file = currentFile();
  const header = document.querySelector('header.top');
  if (header) {
    const menu = VIZ_PAGES.map((page) =>
      `<a href="${page.file}"${page.file === file ? ' class="on"' : ''}>${page.short}</a>`).join('');
    header.innerHTML = `
      <div class="bar">
        <a class="brand" href="index.html">파이썬으로 배우는 자료구조와 알고리즘 이야기 &middot; 시각화 실습실</a>
        <nav aria-label="시각화 화면 목록">${menu}</nav>
      </div>
      <div class="hero">
        <span class="chip">${part}</span>
        <h1>${title}</h1>
        <p class="lead">${PAGE_LEADS[file] || ''}</p>
      </div>`;
  }
  const main = document.querySelector('main');
  if (main && !main.querySelector('.howto')) {
    const guide = document.createElement('div');
    guide.className = 'howto';
    guide.innerHTML = `
      <div><b>1</b><span><strong>값 넣기</strong> 기본 예제가 들어 있어요. 숫자를 바꿔도 됩니다.</span></div>
      <div><b>2</b><span><strong>시작 버튼</strong> 색이 칠해진 버튼을 누르면 준비가 끝나요.</span></div>
      <div><b>3</b><span><strong>한 단계씩</strong> <kbd>다음</kbd> 또는 키보드 <kbd>&rarr;</kbd> 로 넘겨 보세요.</span></div>
      <div><b>4</b><span><strong>예측하고 확인</strong> 넘기기 전에 다음 모습을 먼저 맞혀 보세요.</span></div>`;
    main.insertBefore(guide, main.firstChild);
  }
  const footer = document.querySelector('footer');
  if (footer) {
    footer.innerHTML = '키보드 사용법: <kbd>&larr;</kbd> 이전 단계 &nbsp; <kbd>&rarr;</kbd> 다음 단계 &nbsp; <kbd>Space</kbd> 자동 재생/멈춤'
      + '<br>파이썬으로 배우는 자료구조와 알고리즘 이야기 &middot; 단계별 시각화 &middot; <a href="index.html">전체 목록으로</a>';
  }
}
