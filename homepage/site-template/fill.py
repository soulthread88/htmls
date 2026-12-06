#!/usr/bin/env python3
"""회사 홈페이지 템플릿 채우기 도구.

사용법:
    python3 fill.py pages/cafe_ko.json            # → out/cafe_ko.html
    python3 fill.py pages/*.json                  # 여러 페이지를 한 번에
    python3 fill.py pages/cafe_ko.json -o x.html  # 출력 파일 지정

토큰 파일(JSON):
    {"_extends": "site_ko.json",  ← 공통 토큰 파일(상대 경로). 여러 단계 가능
     "PAGE_SLUG": "cafe", "PAGE_TITLE": "...", ...}
    값을 "@file:logo.txt"처럼 쓰면 그 파일 내용이 들어갑니다(긴 data: 로고 등).

규칙:
  - LANG(ko/en/de/ar)만 정하면 HTML_LANG·DIR·OG_LOCALE과 버튼·메뉴 같은
    고정 문구(T_로 시작하는 토큰)가 자동으로 들어갑니다. 직접 적으면 그 값이 우선합니다.
  - data-opt가 붙은 줄은, 그 줄의 토큰 중 하나라도 비어 있으면 줄째 지워집니다
    (메뉴 8칸 중 5칸만 쓰기, FAQ 2개만 쓰기 등).
  - 검색용 FAQ 데이터(JSON-LD)는 화면의 자주 묻는 질문에서 자동으로 만듭니다.
  - 채우지 않은 토큰이 남으면 목록을 보여 주고 종료 코드 1로 끝납니다.
"""
import argparse, html, json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TOKEN = re.compile(r"\{\{([A-Z0-9_]+)\}\}")

LANG_DEFAULTS = {
    "ko": dict(HTML_LANG="ko", DIR="ltr", OG_LOCALE="ko_KR",
               T_SKIP="본문으로 건너뛰기", T_HOME_ARIA="{SITE} 홈", T_MAIN_MENU="주 메뉴",
               T_LANGUAGE="언어 선택", T_THEME="화면 테마", T_MENU_OPEN="메뉴 열기",
               T_ADDRESS="주소", T_HOURS="영업시간", T_PHONE="전화",
               T_VISIT_US="매장 방문", T_EXPLORE="둘러보기", T_CONTACT="연락처",
               T_BRAND_INTRO="공식 브랜드 소개", T_SUPPORT="주문·고객 지원", T_EMAIL="이메일",
               T_QUICK="빠른 도구", T_TOP="맨 위로 이동", T_ASSISTANT="AI 도우미", T_CLOSE="닫기",
               T_ASSISTANT_INTRO="현재는 페이지 안내형 도우미입니다. 생성형 AI 또는 실시간 주문 데이터에 연결되어 있지 않습니다.",
               T_ASSIST_STAFF="직원에게 문의",
               T_ASSIST_WARN="주문번호·결제정보·주소는 이 도우미에 입력하지 마세요."),
    "en": dict(HTML_LANG="en", DIR="ltr", OG_LOCALE="en_US",
               T_SKIP="Skip to main content", T_HOME_ARIA="{SITE} home", T_MAIN_MENU="Main menu",
               T_LANGUAGE="Language", T_THEME="Display theme", T_MENU_OPEN="Open menu",
               T_ADDRESS="Address", T_HOURS="Hours", T_PHONE="Phone",
               T_VISIT_US="Visit us", T_EXPLORE="Explore", T_CONTACT="Contact",
               T_BRAND_INTRO="Official brand introduction", T_SUPPORT="Orders &amp; customer support", T_EMAIL="Email",
               T_QUICK="Quick tools", T_TOP="Back to top", T_ASSISTANT="AI Assistant", T_CLOSE="Close",
               T_ASSISTANT_INTRO="This is currently a page guide only. It isn’t connected to generative AI or live order data.",
               T_ASSIST_STAFF="Contact our staff",
               T_ASSIST_WARN="Please don’t enter order numbers, payment details or addresses into this assistant."),
    "de": dict(HTML_LANG="de", DIR="ltr", OG_LOCALE="de_DE",
               T_SKIP="Zum Hauptinhalt springen", T_HOME_ARIA="{SITE} Startseite", T_MAIN_MENU="Hauptmenü",
               T_LANGUAGE="Sprache wählen", T_THEME="Darstellung", T_MENU_OPEN="Menü öffnen",
               T_ADDRESS="Adresse", T_HOURS="Öffnungszeiten", T_PHONE="Telefon",
               T_VISIT_US="Besuchen Sie uns", T_EXPLORE="Entdecken", T_CONTACT="Kontakt",
               T_BRAND_INTRO="Offizielle Markenvorstellung", T_SUPPORT="Bestellung &amp; Kundenservice", T_EMAIL="E-Mail",
               T_QUICK="Schnellzugriff", T_TOP="Nach oben", T_ASSISTANT="KI-Assistent", T_CLOSE="Schließen",
               T_ASSISTANT_INTRO="Derzeit handelt es sich nur um eine Seitenhilfe. Sie ist weder mit generativer KI noch mit Live-Bestelldaten verbunden.",
               T_ASSIST_STAFF="Mitarbeitende kontaktieren",
               T_ASSIST_WARN="Bitte geben Sie in diesem Assistenten keine Bestellnummern, Zahlungsdaten oder Adressen ein."),
    "ar": dict(HTML_LANG="ar-SA", DIR="rtl", OG_LOCALE="ar_SA",
               T_SKIP="تخطَّ إلى المحتوى الرئيسي", T_HOME_ARIA="الصفحة الرئيسية لـ {SITE}", T_MAIN_MENU="القائمة الرئيسية",
               T_LANGUAGE="اختيار اللغة", T_THEME="مظهر الصفحة", T_MENU_OPEN="فتح القائمة",
               T_ADDRESS="العنوان", T_HOURS="مواعيد العمل", T_PHONE="الهاتف",
               T_VISIT_US="زوروا متجرنا", T_EXPLORE="تصفّح", T_CONTACT="التواصل",
               T_BRAND_INTRO="التعريف الرسمي بالعلامة", T_SUPPORT="الطلبات &amp; دعم العملاء", T_EMAIL="البريد",
               T_QUICK="أدوات سريعة", T_TOP="العودة إلى الأعلى", T_ASSISTANT="المساعد الذكي", T_CLOSE="إغلاق",
               T_ASSISTANT_INTRO="هذا المساعد حاليًا مجرد دليل للصفحة، وهو غير مرتبط بالذكاء الاصطناعي التوليدي ولا ببيانات الطلبات المباشرة.",
               T_ASSIST_STAFF="التواصل مع الموظفين",
               T_ASSIST_WARN="يُرجى عدم إدخال أرقام الطلبات أو بيانات الدفع أو العناوين في هذا المساعد."),
}

# Soulmaru 기본 색. 회사마다 site_*.json에서 바꿉니다 (#과 6자리 16진수).
COLOR_DEFAULTS = dict(COLOR_DARK="#222b25", COLOR_LIGHT="#f5f0e6", COLOR_PRIMARY="#40533e",
                      COLOR_ACCENT="#b05e2b", COLOR_ACCENT_ON_DARK="#e0a36f", COLOR_WARM="#e7dfd1",
                      COLOR_MUTED="#5a6059", COLOR_FOOTER_BG="#0b100c", COLOR_GOLD="#e8b66a",
                      COLOR_GOLD_LIGHT="#f3cf92")
OTHER_DEFAULTS = dict(ROBOTS="index,follow", THEME_STORAGE_KEY="site-theme")


def load_tokens(path, seen=()):
    path = Path(path).resolve()
    if path in seen:
        sys.exit(f"순환 _extends: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    base = {}
    if "_extends" in data:
        base = load_tokens(path.parent / data["_extends"], seen + (path,))
    for k, v in data.items():
        if k.startswith("_"):
            continue
        # "@file:경로" → 그 파일 내용을 값으로 (로고 data: 주소처럼 긴 값용)
        if isinstance(v, str) and v.startswith("@file:"):
            v = (path.parent / v[6:]).read_text(encoding="utf-8").strip()
        base[k] = v
    return base


def resolve(tokens):
    lang = tokens.get("LANG")
    if lang not in LANG_DEFAULTS:
        sys.exit(f"LANG은 ko/en/de/ar 중 하나여야 합니다 (현재: {lang!r})")
    t = dict(COLOR_DEFAULTS)
    t.update(OTHER_DEFAULTS)
    t.update(LANG_DEFAULTS[lang])
    t.update({k: v for k, v in tokens.items() if not (k.startswith("COLOR_") and not v)})
    t["T_HOME_ARIA"] = t["T_HOME_ARIA"].replace("{SITE}", t.get("SITE_NAME", ""))
    for k, v in t.items():
        if k.startswith("COLOR_") and not re.fullmatch(r"#[0-9a-fA-F]{6}", str(v)):
            sys.exit(f"{k}는 #과 6자리 16진수여야 합니다 (현재: {v!r})")
    if not str(t.get("SITE_URL", "")).endswith("/"):
        sys.exit("SITE_URL은 / 로 끝나야 합니다 (예: https://soulmaru.com/soulmaru/)")
    return {k: "" if v is None else str(v) for k, v in t.items()}


def is_empty(tokens, name):
    return tokens.get(name, "").strip() == ""


def drop_optional(text, tokens):
    # <!--opt:TOKEN--> … <!--/opt:TOKEN--> 블록: TOKEN이 비면 블록(섹션·카드) 통째로 삭제
    def blk(m):
        return m.group(2) if not is_empty(tokens, m.group(1)) else ""
    prev = None
    while prev != text:
        prev = text
        text = re.sub(r"<!--opt:([A-Z0-9_]+)-->\n?(.*?)<!--/opt:\1-->\n?", blk, text, flags=re.S)
    out = []
    for line in text.split("\n"):
        if "data-opt" in line and "data-opt-group" not in line:
            if any(is_empty(tokens, n) for n in TOKEN.findall(line)):
                continue
        out.append(line)
    text = "\n".join(out)
    # 항목이 하나도 남지 않은 묶음(꼬리말 고객 지원 칸 등)은 통째로 삭제
    text = re.sub(r"<div data-opt-group>(?:(?!<li).)*?</ul></div>\n?", "", text, flags=re.S)
    return text.replace(" data-opt-group", "").replace(" data-opt", "")


def plain(v):
    return html.unescape(re.sub(r"<br\s*/?>", " ", re.sub(r"<(?!br)[^>]+>", "", v))).strip()


def fill(text, tokens, missing):
    def sub(m):
        name = m.group(1)
        if name not in tokens:
            missing.add(name)
            return m.group(0)
        return tokens[name]

    def sub_json(block):
        def j(m):
            name = m.group(1)
            if name not in tokens:
                missing.add(name)
                return m.group(0)
            return json.dumps(plain(tokens[name]), ensure_ascii=False)[1:-1]
        return TOKEN.sub(j, block.group(0))

    text = re.sub(r'<script type="application/ld\+json"[^>]*>.*?</script>', sub_json, text, flags=re.S)
    return TOKEN.sub(sub, text)


def build_faq(text, lang):
    qa = re.findall(r"<details><summary>(.*?)</summary><p>(.*?)</p></details>", text, re.S)
    m = re.search(r'<script type="application/ld\+json" id="ld-faq">.*?</script>\n?', text, re.S)
    if not m:
        return text
    if not qa:
        return text[:m.start()] + text[m.end():]
    data = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang,
            "mainEntity": [{"@type": "Question", "name": plain(q),
                            "acceptedAnswer": {"@type": "Answer", "text": plain(a)}} for q, a in qa]}
    new = '<script type="application/ld+json" id="ld-faq">' + json.dumps(data, ensure_ascii=False) + "</script>\n"
    return text[:m.start()] + new + text[m.end():]


def main():
    ap = argparse.ArgumentParser(description="템플릿 토큰 채우기")
    ap.add_argument("tokens", nargs="+", help="토큰 JSON 파일(들)")
    ap.add_argument("-t", "--template", default=str(HERE / "template.html"))
    ap.add_argument("-o", "--out", help="출력 파일(파일 하나일 때) 또는 폴더")
    a = ap.parse_args()
    template = Path(a.template).read_text(encoding="utf-8")
    failed = False
    for tf in a.tokens:
        tokens = resolve(load_tokens(tf))
        text = re.sub(r"<!--\s*=+\s*TEMPLATE-INFO.*?-->\n", "", template, count=1, flags=re.S)
        text = drop_optional(text, tokens)
        empty = sorted({n for n in TOKEN.findall(text) if n in tokens and is_empty(tokens, n)}
                       - {"HERO_POSTER"})
        missing = set()
        text = fill(text, tokens, missing)
        text = build_faq(text, tokens["HTML_LANG"])
        name = f'{tokens.get("PAGE_SLUG", "page")}_{tokens["LANG"]}.html'
        if a.out and (len(a.tokens) == 1 and a.out.endswith(".html")):
            out = Path(a.out)
        else:
            out = Path(a.out or "out") / name
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
        print(f"✔ {tf} → {out}")
        if missing:
            failed = True
            print("  ✖ 채우지 않은 토큰: " + ", ".join(sorted(missing)))
        if empty:
            print("  ! 비어 있는 토큰(필수 자리): " + ", ".join(empty))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
