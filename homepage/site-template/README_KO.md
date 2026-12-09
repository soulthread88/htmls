# 회사 홈페이지 제작 템플릿 (Soulmaru 사이트 기반)

Soulmaru 카페 사이트(`homepage/diesynthese/`, 32페이지 · ko/en/de/ar)의 머리말·꼬리말·디자인·스크립트를
그대로 옮겨, 다른 회사 홈페이지를 같은 방식으로 만들 수 있게 한 템플릿입니다.

## 폴더 구성

| 파일 | 내용 |
|---|---|
| `template.html` | `{{토큰}}` 자리가 있는 페이지 틀 (CSS·JS 모두 안에 들어 있음) — 카페 페이지 섹션 5개 |
| `template2.html` | template.html + 스토리·숍 페이지 섹션 6개 (섹션별로 켜고 끌 수 있음) |
| `fill.py` | 토큰 파일(JSON)을 읽어 완성 페이지를 만드는 도구 |
| `starter/site_ko.json` | 회사 공통 토큰 빈 양식 (회사·언어마다 한 벌) |
| `starter/page_ko.json` | 페이지 한 장 토큰 빈 양식 |
| `examples/` | Soulmaru 카페 페이지(한국어·아랍어, template.html)와 스토리+숍 예시(template2.html) |

## 새 회사 홈페이지 만드는 순서

1. **폴더 정하기** — 예: 회사 폴더 이름을 `acme`로 정하면
   - 페이지: `htmls/homepage/acme/` → 라이브 주소 `https://soulmaru.com/acme/`
   - 이미지: `imgs/homepage/acme/`, 영상: `videos/homepage/acme/`
2. **공통 토큰 채우기** — `starter/site_ko.json`을 복사해 회사 이름, 주소(`SITE_URL`), 로고, 연락처, 메뉴, 색을 넣습니다.
   다른 언어는 `site_en.json`처럼 복사해서 `LANG`과 글자만 바꿉니다.
3. **페이지 토큰 채우기** — 페이지마다 `starter/page_ko.json`을 복사해 `PAGE_SLUG`(파일 이름 앞부분)와 본문 글을 넣습니다.
4. **만들기**
   ```bash
   python3 fill.py acme/*.json -o ../acme/
   ```
   `acme/about_ko.html`, `acme/about_en.html` … 처럼 `PAGE_SLUG_언어.html` 이름으로 만들어집니다.
   채우지 않은 토큰이 있으면 목록을 보여 줍니다.
5. **확인** — 브라우저로 열어 메뉴, 언어 전환(KO/EN/DE/AR), DARK/LIGHT, 모바일 메뉴, 이미지 '교체'·확대를 봅니다.
6. **공개** — 다 되면 `ROBOTS`를 `noindex,follow` → `index,follow`로 바꿉니다.

섹션 구성을 바꾸고 싶으면 완성된 HTML을 직접 고쳐도 되고, `template.html`을 복사해 섹션을 더하거나 뺀 회사 전용 틀을 만들어도 됩니다.
섹션은 `[섹션: …]` 주석 단위로 복사·삭제·순서 변경할 수 있습니다.

## 페이지 구성 (template.html)

| 순서 | 섹션 | 주요 토큰 |
|---|---|---|
| 공통 | 머리말: 로고 · 메뉴 8칸 · KO/EN/DE/AR · DARK/LIGHT · 모바일 메뉴 | `LOGO_URL`, `NAV_1~8_SLUG/LABEL` |
| 1 | 첫 화면: 배경 영상 + 제목 | `HERO_*` |
| 2 | 특징 4칸 (사진+제목+설명) + 넓은 사진 1장 | `FEATURES_*`, `FEATURE_1~4_*`, `WIDE_*` |
| 3 | 안내 정보: 주소·시간·전화 + 옆 상자 + 버튼 | `INFO_*`, `ADDRESS`, `HOURS`, `PHONE` |
| 4 | 행동 유도 띠 + 버튼 2개 | `CTA_*` |
| 5 | 자주 묻는 질문 (최대 5개) | `FAQ_TITLE`, `FAQ_1~5_Q/A` |
| 공통 | 꼬리말: 사진 · 로고 · 주소 · 메뉴 · 연락처 · 고객 지원 링크 8칸 | `FOOTER_*`, `SUPPORT_1~8_URL/LABEL` |
| 공통 | 떠 있는 Top / AI 도우미 버튼 | `ASSIST_1~3_SLUG/LABEL` |

Soulmaru 사이트의 다른 페이지(커피·숍·스토리 등)에만 있는 섹션이 필요하면 해당 파일에서 `<section>`을 복사해 붙이면 됩니다. CSS가 같아서 그대로 맞습니다.

## template2.html — 스토리·숍 섹션 포함판

`template.html`의 섹션에 Soulmaru **스토리**·**숍** 페이지 섹션을 더한 틀입니다. 토큰과 채우기 방법은 같고, 만들 때 `-t template2.html`만 붙입니다.

```bash
python3 fill.py -t template2.html acme/about_ko.json -o ../acme/
```

**섹션 끄기**: 섹션마다 제목 토큰이 있습니다. 그 토큰을 비우면(`""`) 섹션이 통째로 빠집니다. 그래서 한 틀로 소개 페이지, 숍 페이지, 스토리 페이지를 모두 만들 수 있습니다.

| 순서 | 섹션 | 끄는 토큰 (비우면 빠짐) | 주요 토큰 |
|---|---|---|---|
| 1 | 첫 화면 영상 | (항상 있음) | `HERO_*` |
| 2 | 특징 4칸 + 넓은 사진 (카페) | `FEATURES_TITLE` | `FEATURE_1~4_*`, `WIDE_*` |
| 3 | 스토리 A: 밝은 배경, 글 왼쪽·사진 오른쪽 | `STORY_A_TITLE` | `STORY_A_EYEBROW/TEXT/IMG/ALT/CREDIT/LINK_SLUG/LINK_LABEL` |
| 4 | 스토리 B: 어두운 배경, 사진 왼쪽·글 오른쪽 | `STORY_B_TITLE` | `STORY_B_*` (위와 같은 이름) |
| 5 | 스토리 C: 밝은 배경, 사진 왼쪽(반전) | `STORY_C_TITLE` | `STORY_C_*` |
| 6 | 구매 안내 (숍): 버튼 3개 + 4단계 + 주문 확인 상자 | `BUY_TITLE` | `BUY_EYEBROW`, `BUY_1~3_URL/LABEL`, `STEP_1~4_TITLE/TEXT`, `ORDER_TITLE/TEXT/URL/LABEL`, `BUY_NOTE` |
| 7 | 상품 목록 (숍): 카드 최대 8개 | `PRODUCTS_TITLE` | `PRODUCTS_EYEBROW/TEXT/MORE_URL/MORE_LABEL`, `PRODUCT_1~8_IMG/NAME/SUB/NOTE/PRICE/URL/BUY_LABEL` |
| 8 | 팀·사람 소개 (어두운 띠) | `TEAM_TITLE` | `TEAM_EYEBROW/TEXT` |
| 9 | 안내 정보 (주소·시간·전화) | `INFO_TITLE` | template.html과 같음 |
| 10 | 행동 유도 띠 | `CTA_TITLE` | template.html과 같음 |
| 11 | 자주 묻는 질문 | `FAQ_TITLE` | template.html과 같음 |
| 12 | 자료 출처 한 줄 | `SOURCE_NOTE` | 링크 HTML 사용 가능 |

- 상품 카드는 `PRODUCT_n_NAME`을 비우면 그 카드가 빠집니다. 부제·설명·가격·구매 버튼도 비우면 그 줄만 빠집니다.
- 상품 사진은 다른 이미지처럼 `IMG_BASE` 뒤의 파일 이름으로 적습니다. 다른 브랜드 상품 사진·가격은 쓰지 않습니다.
- 구매 안내의 단계 4개(`STEP_n_*`)와 버튼 3개(`BUY_n_*`)도 비우면 그 칸만 빠집니다.
- 예시: `python3 fill.py -t template2.html examples/story_ko.json -o /tmp/out` → 스토리 페이지 + 구매 안내 + 상품 카드 2개 (특징·안내 정보 섹션은 꺼 둠).

## 토큰 목록

### 회사 공통 (site_*.json)

| 토큰 | 뜻 | 예 (Soulmaru) |
|---|---|---|
| `LANG` | 언어 `ko`/`en`/`de`/`ar` | `ko` |
| `SITE_NAME` | 회사·브랜드 이름 | `Soulmaru` |
| `SITE_URL` | 사이트 절대 주소, **/로 끝남** | `https://soulmaru.com/soulmaru/` |
| `IMG_BASE` | 이미지 폴더 주소, /로 끝남 | `https://raw.githubusercontent.com/soulthread88/imgs/main/homepage/diesynthese/` |
| `LOGO_URL` / `LOGO_DARK_URL` | 밝은 배경용 / 어두운 배경용 로고 (주소 또는 `data:` 값) | `@file:soulmaru-logo-light.txt` |
| `OG_IMAGE` | 공유 미리보기 이미지 전체 주소 | |
| `EMAIL`, `PHONE`, `PHONE_TEL` | 이메일, 화면용 전화, 전화 걸기용(+국가번호, 숫자만) | `+82-10-7545-7238`, `+821075457238` |
| `INSTAGRAM_URL`, `BRAND_INTRO_URL` | 인스타그램, 브랜드 소개 링크 (비우면 줄 삭제) | |
| `FOOTER_PHOTO`, `FOOTER_PHOTO_ALT` | 꼬리말 세로 사진 파일 이름(IMG_BASE 뒤), 설명 | |
| `FOOTER_TAG`, `FOOTER_ADDR` | 꼬리말 한 줄 소개, 주소 (`<br>` 사용 가능) | |
| `NAV_n_SLUG`, `NAV_n_LABEL` | 메뉴 n번: 파일 이름 앞부분, 글자 (n=1~8) | `cafe`, `카페` |
| `SUPPORT_n_URL`, `SUPPORT_n_LABEL` | 꼬리말 '주문·고객 지원' 링크 (n=1~8, 전부 비우면 칸 삭제) | 카페24 쇼핑몰 주소 |
| `ASSIST_n_SLUG`, `ASSIST_n_LABEL` | AI 도우미 안 바로가기 3개 | `visit`, `매장 위치·연락처` |
| `THEME_STORAGE_KEY` | DARK/LIGHT 기억용 이름 (회사마다 다르게) | `ds-theme` |
| `COLOR_*` | 색 10가지 (아래 표) | |

### 페이지 (page_*.json)

| 토큰 | 뜻 |
|---|---|
| `PAGE_SLUG` | 파일 이름 앞부분 (`about` → `about_ko.html`). 첫 페이지는 `index` |
| `PAGE_TITLE`, `META_DESCRIPTION` | 브라우저 제목, 검색 설명 (구조화 데이터에도 자동 반영) |
| `ROBOTS` | 준비 중 `noindex,follow`, 공개 시 `index,follow` |
| `HERO_EYEBROW`, `HERO_TITLE`, `HERO_TEXT` | 첫 화면 작은 제목, 큰 제목, 설명 |
| `HERO_VIDEO_MP4`, `HERO_VIDEO_WEBM` | 배경 영상 주소 (하나만 있어도 됨) |
| `HERO_POSTER`, `HERO_VIDEO_ALT`, `HERO_VIDEO_CREDIT` | 영상 대기 화면(선택), 영상 설명, 출처 표기 |
| `FEATURES_EYEBROW/TITLE/TEXT` | 특징 섹션 머리 |
| `FEATURE_n_IMG/ALT/CREDIT/TITLE/TEXT` | 특징 칸 n (n=1~4) |
| `WIDE_IMG`, `WIDE_ALT`, `WIDE_CREDIT` | 넓은 사진 |
| `INFO_EYEBROW`, `INFO_TITLE`, `ADDRESS`, `HOURS` | 안내 정보 |
| `INFO_BUTTON_SLUG/LABEL`, `INFO_SIDE_TITLE/TEXT` | 안내 버튼, 옆 상자 |
| `CTA_TITLE`, `CTA_1~2_SLUG/LABEL` | 행동 유도 띠 |
| `FAQ_TITLE`, `FAQ_n_Q`, `FAQ_n_A` | 자주 묻는 질문 (n=1~5, 비운 것은 삭제) |

### 자동으로 들어가는 것 (LANG만 정하면 됨)

- `HTML_LANG`, `DIR`(ar은 `rtl`), `OG_LOCALE`
- `T_`로 시작하는 고정 문구 22개: "본문으로 건너뛰기", "메뉴 열기", "주소/영업시간/전화", 꼬리말 제목, AI 도우미 안내 등 — Soulmaru 4개 언어 문구 그대로. 바꾸고 싶으면 JSON에 같은 이름으로 적으면 그 값이 우선합니다.

### 색 (COLOR_*)

`#`과 6자리 16진수로 적습니다. 비우면 Soulmaru 색이 들어갑니다.

| 토큰 | 쓰이는 곳 | Soulmaru |
|---|---|---|
| `COLOR_DARK` | 어두운 띠·글자·브라우저 색 | `#222b25` |
| `COLOR_LIGHT` | 밝은 배경 | `#f5f0e6` |
| `COLOR_PRIMARY` | 버튼·강조 배경 | `#40533e` |
| `COLOR_ACCENT` | 현재 언어·포커스 표시 | `#b05e2b` |
| `COLOR_ACCENT_ON_DARK` | 다크 모드의 강조 | `#e0a36f` |
| `COLOR_WARM` | 따뜻한 보조 배경 | `#e7dfd1` |
| `COLOR_MUTED` | 흐린 글자 | `#5a6059` |
| `COLOR_FOOTER_BG` | 꼬리말 배경 | `#0b100c` |
| `COLOR_GOLD`, `COLOR_GOLD_LIGHT` | 꼬리말 제목, 링크 강조 | `#e8b66a`, `#f3cf92` |

## 채우기 규칙 (fill.py)

- `"_extends": "site_ko.json"` — 공통 토큰을 불러온 뒤 페이지 값으로 덮어씁니다.
- `"@file:파일"` — 긴 값(로고 `data:` 주소 등)을 파일에서 읽습니다.
- 값에 HTML(`<br>`, `&amp;`, `<span>`)을 넣을 수 있습니다. 검색용 구조화 데이터에는 태그를 빼고 들어갑니다.
- **섹션 끄기(template2)**: `<!--opt:토큰-->` … `<!--/opt:토큰-->`로 감싼 부분은 그 토큰이 비면 통째로 지워집니다.
- **빈 값 = 그 줄 삭제**: 메뉴, FAQ, 고객 지원 링크, 영상 소스, 인스타그램, CTA 버튼, 꼬리말 사진처럼 `data-opt` 표시가 있는 줄은 토큰이 비면 사라집니다.
- 검색용 FAQ 데이터는 화면의 질문·답에서 자동으로 만듭니다 (따로 맞출 필요 없음).
- 완성 파일에는 템플릿 안내 주석과 `data-opt` 표시가 남지 않습니다.

## 지켜야 할 규칙 (Soulmaru 사이트에서 정한 것)

1. **링크는 절대 주소** — 모든 메뉴·버튼은 `SITE_URL`로 시작합니다. 상대 주소는 Claude 미리보기에서 다른 사이트로 열립니다.
2. **이미지는 GitHub 주소로만** — `soulthread88/imgs/homepage/<회사폴더>/`에 올리고 `raw.githubusercontent.com` 주소로 씁니다. base64로 넣지 않습니다(로고만 예외 가능).
   영상은 `soulthread88/videos`에 두고 `cdn.jsdelivr.net/gh/soulthread88/videos@main/...`로 연결합니다.
3. **이미지 대원칙(자동)** — 모든 이미지에 오른쪽 위 '교체' 버튼(가까이 가면 보임), 그 밖을 누르면 확대. 로고처럼 제외할 이미지는 `data-nobox`.
4. **이미지가 없으면** 깨진 그림 대신 "이미지 준비 중: (설명)" 문구가 나옵니다(언어별 자동). 그래서 `alt` 설명을 꼭 적습니다.
5. **출처 표기** — 사진·영상 아래 `*_CREDIT`에 원작자·출처·이용허락을 적습니다. 확인 전이면 "대표 자료 · 원작자·원출처·이용허락 확인 후 게시".
6. **CSS·JS는 페이지 안에** — 외부 파일이 없어도 화면이 깨지지 않게 모두 넣어 두었습니다. 공통 디자인을 바꾸면 `template.html`을 고친 뒤 다시 `fill.py`로 만듭니다.
7. **아랍어(ar)** — `LANG: "ar"`이면 오른쪽→왼쪽 배치, 아랍어 글꼴, 버튼 위치 반전이 자동입니다. 전화·이메일은 왼쪽→오른쪽으로 유지됩니다.
8. **머리말·꼬리말은 모든 페이지 동일** — 공통 토큰 파일 하나에서만 고칩니다.

## 배포 (카페24 FTP)

- 서버 폴더: `www/<회사폴더>/` → 주소 `https://soulmaru.com/<회사폴더>/`
- **직접 올리기**: 완성된 `*.html`을 FTP 프로그램으로 `www/<회사폴더>/`에 올립니다.
- **자동 올리기**: `htmls/.github/workflows/deploy-soulmaru.yml`에 아래 단계를 추가하고, `on.push.paths`에 `'homepage/<회사폴더>/**'`를 넣습니다. FTP 비밀값(`FTP_SERVER` 등)은 이미 등록돼 있습니다.
  ```yaml
      - name: <회사> → www/<회사폴더>/
        uses: SamKirkland/FTP-Deploy-Action@v4.4.0
        with:
          server: ${{ secrets.FTP_SERVER }}
          username: ${{ secrets.FTP_USERNAME }}
          password: ${{ secrets.FTP_PASSWORD }}
          port: 21
          local-dir: homepage/<회사폴더>/
          server-dir: www/<회사폴더>/
          exclude: |
            **/*.json
            **/*template*.html
            **/*README*
  ```
- 이 템플릿 폴더(`homepage/site-template/`)는 배포 대상이 아닙니다.
- 올린 뒤 확인: 메뉴 링크, 언어 4개 전환, DARK/LIGHT, 모바일 메뉴, 이미지 교체·확대, 전화·이메일 링크.

## 예시 다시 만들기

```bash
cd homepage/site-template
python3 fill.py examples/cafe_ko.json examples/cafe_ar.json -o /tmp/out
python3 fill.py -t template2.html examples/story_ko.json -o /tmp/out
```
→ Soulmaru 카페 페이지(한국어·아랍어)와 스토리+숍 예시 페이지가 나옵니다.
