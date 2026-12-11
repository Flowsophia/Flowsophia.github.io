# Flowsophia.com 새 사이트 (영문 기본 + 한국어)

## 폴더 구성

| 경로 | 내용 |
|---|---|
| 저장소 최상위 | 실제 웹사이트 (영문 페이지, `ko/`, `assets/`) |
| `index.html` 외 3개 | 영문 페이지 (기본) — 홈, 시(poems), 노래(songs), 문의(contact) |
| `ko/` | 한국어 페이지 4개. 각 페이지 오른쪽 위 버튼으로 영문 ↔ 한국어 전환 |
| `assets/` | 스타일(site.css), 스크립트(site.js), 사진(img/) |
| `_build/content/songs/*.txt` | 노래별 원문: 한국어 가사, 영어 가사, 한국어 시, 영어 시 |
| `_build/build.py` | content 내용을 읽어 사이트 HTML을 다시 만드는 스크립트 |

## 올리는 방법

flowsophia.com은 GitHub 저장소 `Flowsophia/Flowsophia.github.io`(GitHub Pages)에서 운영됩니다. 이 저장소에서는 사이트 파일이 저장소 최상위에 있고, 만드는 도구는 `_build/` 폴더에 있습니다. `_build/`는 GitHub Pages가 공개하지 않습니다.

- 새 사이트는 `renewal-2026-11` 브랜치에 있습니다. 이 브랜치를 `main`에 합치는(merge) 순간 www.flowsophia.com이 새 사이트로 바뀝니다.
- 기존 `blogcontact.html`, `blogtalkcontact.html`(블로그에서 연결된 문의 페이지)과 `CNAME`은 그대로 두었습니다.
- 기존 `index.html`, `contact.html`은 새 페이지로 바뀌며, 이전 버전은 Git 기록에 남아 언제든 되돌릴 수 있습니다.

## 문의 양식

새 문의 양식은 기존 블로그 문의 페이지가 쓰던 Web3Forms 키로 메일함에 바로 전달됩니다(`assets/site.js` 맨 위 `FORM_KEY`). 전송에 실패하면 방문자에게 이메일로 보내는 방법을 안내합니다.

## 노래·시 추가하기

1. `content/songs/` 안의 파일 하나를 복사해 이름을 바꿉니다.
2. `=== meta`(제목, 유튜브 ID, 블로그 주소), `=== ko_lyrics`, `=== en_lyrics`, `=== ko_poem`, `=== en_poem`을 채웁니다.
3. `build.py`의 `SERIES` 목록에 id를 넣고(링크만 있던 곡이면 `LINK_ONLY`에서 지웁니다), `python3 _build/build.py`를 실행합니다.

## 아직 남은 일

- **블로그 글에서 추가 중인 작품**: 2026-12-11 받은 블로그 PDF 89개를 묶음별로 반영하고 있습니다.
- **사이트에 아직 없는 노래**: 등대의 명상, 가장 먼저 안아줄게, 등대와 햇살, 갈매기와 등대, 구름과 등대, 등대와 그림자, 네잎클로버와 등대, 등대는 시간을 거꾸로 비춘다, 영원보다 한순간, 등대(울지 못하는 등대), 등대 — 빛과 선율의 고백, 등대의 마음, 함께 새벽을 열다 등.
- **첫 시집 7편 전문**: 지금은 제목과 한 줄 소개만 있습니다.
- **유튜브 링크 확인**: 「가을 등대」, 「그윽한 불빛」(3부)은 영상 주소를 몰라 채널 링크로 연결했습니다.
- **아마존 링크 확인**: 기존 사이트는 `a.co/d/080VuxnV`, 유튜브 설명란은 `a.co/d/0fh54EFk`를 씁니다. 지금은 뒤의 주소를 썼습니다.
