# GitHub에 올리고 사이트로 공개하기 (처음 하는 분을 위한 안내)

이 파일은 저자(선생님)용 안내입니다. 학생에게 보이는 본문 목차(TOC.md)에는 들어가지 않습니다.
같은 내용을 브라우저에서 보기 좋게 만든 `SETUP_GUIDE.html` 도 함께 있습니다. 더블클릭해서 열어 보세요.

## 0. 먼저 알아 둘 것

- 이 폴더(`김동균 파이썬 자료구조 작성중`) **안에 있는 내용 전체**가 GitHub 저장소의 맨 위(루트)에 그대로 들어가야 합니다.
  폴더 자체를 한 번 더 감싸서 올리면 안 됩니다. 저장소 첫 화면에 `README.md`, `index.html`, `pages`, `visualizer` 등이 바로 보여야 정상입니다.
- 모든 링크는 `https://github.com/nabilera1/DSA-in-Python` 저장소의 `main` 브랜치를 기준으로 만들어져 있습니다. 저장소 이름을 바꾸지 마세요.
- 올린 뒤 학생들이 쓰는 주소는 세 가지입니다.

| 용도 | 주소 |
|---|---|
| 책 첫 화면 (예쁜 웹페이지) | https://nabilera1.github.io/DSA-in-Python/ |
| 시각화 실습실 | https://nabilera1.github.io/DSA-in-Python/visualizer/ |
| 저장소 (본문, 코드, 노트북) | https://github.com/nabilera1/DSA-in-Python |

## 1. 올리는 방법 A - GitHub Desktop (추천)

마우스만으로 할 수 있고, 나중에 내용을 고쳐 다시 올릴 때도 가장 편합니다. 파일 개수 제한도 없습니다.

1. https://desktop.github.com 에서 GitHub Desktop을 설치하고 실행합니다.
2. **File > Options > Accounts** 에서 GitHub 계정(nabilera1)으로 로그인합니다.
3. **File > Clone repository** 를 누르고 목록에서 `nabilera1/DSA-in-Python` 을 고릅니다.
   Local path(내 컴퓨터에 둘 위치)는 바탕 화면 등 찾기 쉬운 곳으로 정하고 **Clone** 을 누릅니다.
   - 저장소를 아직 만들지 않았다면: **File > New repository** 에서 Name을 `DSA-in-Python` 으로 만들고, 다음 단계를 마친 뒤 **Publish repository** 를 누르면 됩니다. 이때 "Keep this code private" 체크를 **해제**해야 GitHub Pages(무료)가 켜집니다.
4. 윈도우 탐색기에서 `김동균 파이썬 자료구조 작성중` 폴더를 열고, **안에 있는 모든 파일과 폴더**를 Ctrl+A로 선택해 복사(Ctrl+C)합니다.
5. 3번에서 만든 `DSA-in-Python` 폴더를 열고 붙여넣기(Ctrl+V) 합니다. 같은 이름의 파일이 있다고 물으면 **덮어쓰기**를 고릅니다.
6. GitHub Desktop으로 돌아오면 왼쪽에 바뀐 파일 목록이 보입니다. 왼쪽 아래 Summary 칸에 `교재 자료 올리기` 처럼 적고 **Commit to main** 을 누릅니다.
7. 위쪽의 **Push origin** 을 누르면 업로드가 끝납니다.

## 2. 올리는 방법 B - 웹 브라우저에서 끌어다 놓기

프로그램 설치 없이 할 수 있지만, GitHub 웹에서는 **한 번에 100개 파일까지만** 올릴 수 있습니다(파일 하나는 25MB까지). 이 자료는 파일이 약 150개이므로 **두 번에 나눠** 올립니다.

1. https://github.com/nabilera1/DSA-in-Python 에 들어갑니다. (저장소가 없다면 오른쪽 위 **+ > New repository** 에서 이름을 `DSA-in-Python`, 공개 범위를 **Public** 으로 만듭니다.)
2. **Add file > Upload files** 를 누릅니다. (빈 저장소라면 화면의 "uploading an existing file" 글자를 누릅니다.)
3. **첫 번째 묶음**: 탐색기에서 아래 항목을 선택해 브라우저 화면으로 끌어다 놓습니다.
   `code`, `notebooks`, `tests`, `teacher`, `tools` 폴더
4. 아래쪽 **Commit changes** 를 누르고 업로드가 끝날 때까지 기다립니다.
5. **두 번째 묶음**: 다시 **Add file > Upload files** 를 누르고 나머지를 모두 끌어다 놓습니다.
   `assets`, `downloads`, `pages`, `visualizer` 폴더와 `README.md`, `TOC.md`, `index.html`, `SETUP_GUIDE.md`, `SETUP_GUIDE.html`, `.gitignore`, `.nojekyll` 파일
   - `.gitignore`, `.nojekyll` 처럼 점으로 시작하는 파일이 탐색기에서 안 보이면 **보기 > 숨긴 항목** 을 체크하세요. 이 두 파일은 빠져도 사이트는 동작합니다.
6. 다시 **Commit changes** 를 누릅니다.

## 3. 사이트 켜기 (GitHub Pages)

시각화 화면과 책 첫 화면을 웹사이트로 보이게 하는 설정입니다. 한 번만 하면 됩니다.

1. 저장소 화면 위쪽의 **Settings** 를 누릅니다.
2. 왼쪽 메뉴에서 **Pages** 를 누릅니다.
3. **Build and deployment** 의 Source를 **Deploy from a branch** 로 둡니다.
4. Branch를 **main**, 폴더를 **/ (root)** 로 고르고 **Save** 를 누릅니다.
5. 1~3분 뒤 페이지를 새로고침하면 위쪽에 "Your site is live at ..." 주소가 나타납니다.
   https://nabilera1.github.io/DSA-in-Python/ 을 열어 책 첫 화면이 보이면 성공입니다.

## 4. 잘 올라갔는지 확인하기

| 확인할 것 | 정상인 모습 |
|---|---|
| 저장소 첫 화면 | `README.md` 내용(책 소개와 바로 가기 표)이 아래에 보인다 |
| 책 첫 화면 | https://nabilera1.github.io/DSA-in-Python/ 에 보라색 표지와 8개 단원 카드가 보인다 |
| 시각화 | 카드 하나를 누르고 시작 버튼, 다음 버튼을 누르면 그림이 움직인다 |
| Colab 실습 | 본문의 "Colab에서 열기" 배지를 누르면 노트북이 열리고, 첫 칸 실행 후 채점이 된다 |

자주 생기는 문제

- **404 페이지가 뜬다**: Pages를 켠 직후에는 몇 분 걸립니다. 5분 뒤 다시 열어 보세요. 그래도 안 되면 저장소가 Public인지, `index.html` 이 저장소 맨 위에 있는지 확인하세요.
- **저장소 안에 `김동균 파이썬 자료구조 작성중` 폴더가 하나 더 생겼다**: 폴더째 올린 경우입니다. 폴더 안의 내용을 꺼내 다시 올리고, 감싼 폴더는 지웁니다.
- **Colab에서 파일을 못 찾는다고 나온다**: 저장소가 Private이면 Colab이 읽지 못합니다. Public으로 바꾸세요.

## 5. 위키독스와 연결하기

위키독스의 '깃허브 연동 책'은 저장소의 `README.md`(책 요약), `TOC.md`(목차), `pages/`(본문), `assets/`(이미지)를 읽습니다. 이 저장소는 그 구조에 맞춰 만들었습니다.

1. 위키독스에서 **깃허브 책 만들기**를 누르고 GitHub 계정을 연결합니다.
2. 위키독스 화면 안내에 따라 이 저장소를 연결합니다. 위키독스가 연동용 저장소를 따로 만들어 주는 경우에는 이 저장소의 `README.md`, `TOC.md`, `pages/`, `assets/` 를 그 저장소에도 같은 방법(1장)으로 올립니다.
3. 위키독스는 페이지를 **제목 순서로 정렬**하므로 모든 제목 앞에 번호(00., 01., 02-1. ...)를 붙여 두었습니다.
4. 바로 반영되지 않으면 위키독스의 **책 수정 > 깃허브** 탭에서 "지금 동기화"를 누릅니다.

본문의 시각화, Colab, 코드 내려받기 링크는 모두 인터넷 절대 주소이므로 위키독스에서 눌러도 그대로 열립니다. 정답 접기(`<details>`)가 위키독스에서 어떻게 보이는지는 첫 동기화 뒤 한 번 확인해 주세요.

## 6. 내용을 고친 뒤 다시 올리기

- 글(`pages/*.md`)이나 시각화(`visualizer/*.html`)만 고쳤다면: 고친 파일을 저장한 뒤 GitHub Desktop에서 **Commit to main > Push origin** 만 누르면 됩니다. 사이트에는 1~2분 뒤 반영됩니다.
- 코딩 문제(`tools/problem_specs/`)를 고쳤다면 파이썬으로 아래 명령을 차례로 실행해 노트북과 본문을 다시 만든 뒤 올립니다.

```bash
python tools/build_notebooks.py      # 문제 명세 -> 학생용/해답용 노트북 (모범 답안 자동 검증)
python tools/build_pages.py          # 본문의 링크 표, 코딩 테스트 구역, zip 파일 갱신
python tests/test_all.py             # 전체 코드 무작위 검증
python tools/verify_notebooks.py     # 노트북을 실제로 실행해 확인 (nbclient 필요)
python tools/make_illustrations.py   # 삽화를 고쳤을 때만 (cairosvg 필요)
```

## 7. 공개 전에 확인할 저작권 사항

- `code/`의 프로그램은 원본 교재 「[개정판] 파이썬과 함께하는 자료구조의 이해」의 프로그램을 바탕으로 다시 작성했습니다. 공개 저장소에 올리기 전에 원저자 또는 출판사의 이용 허락 범위를 확인하기를 권합니다.
- 원본 교재의 그림과 표, PPT, 해답 PDF는 이 저장소에 넣지 않았습니다. 출판사 자료이므로 공개 저장소에 올리지 마세요.
- `notebooks/solutions/`(해답 노트북)와 각 페이지의 정답은 저장소가 공개되면 학생도 볼 수 있습니다. 시험에 그대로 쓸 문제는 따로 보관하세요.
