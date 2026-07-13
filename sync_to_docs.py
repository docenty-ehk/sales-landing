# public\ → docs\ 배포 동기화 (260713 · GitHub Pages용)
# 작업은 계속 public\에서, 배포 직전 이 스크립트로 docs\를 재생성한다 — docs\ 직접 수정 금지.
#   실행: C:\Docenty_runtime\pde_venv\Scripts\python.exe sync_to_docs.py
# 변환 내용 (construction):
#   1) <head>에 noindex,nofollow 메타 주입 (검색 색인 방지)
#   2) 로고 → ../_assets/ 공용 경로
#   3) CTA(./inquiry.html 3곳) → Worker 문의폼 절대주소 (Pages에 폼 복제 금지 — 역할 분리)
#   4) UTM 전파 셀렉터를 Worker 주소 기준으로 교체 (크로스 도메인이라 쿼리스트링으로만 전달됨)
# 전역 산출: robots.txt(전체 Disallow), .nojekyll(★ 없으면 Jekyll이 _assets 폴더를 배포에서 제외함)
import pathlib, shutil, sys

HERE = pathlib.Path(__file__).parent
PUBLIC = HERE.parent / "public"
DOCS = HERE / "docs"
INQUIRY_URL = "https://docenty-inquiry.docenty.workers.dev/"

def transform_construction():
    html = (PUBLIC / "construction-ai" / "index.html").read_text(encoding="utf-8")
    replacements = [
        ('<meta name="viewport" content="width=device-width, initial-scale=1.0">',
         '<meta name="viewport" content="width=device-width, initial-scale=1.0">\n<meta name="robots" content="noindex, nofollow">'),
        ('src="./assets/docenty-logo.png"', 'src="../_assets/docenty-logo.png"'),
        ('href="./inquiry.html"', 'href="' + INQUIRY_URL + '"'),
        ("""a[href*="inquiry.html"]""", """a[href*="docenty-inquiry"]"""),
    ]
    for old, new in replacements:
        if old not in html:
            sys.exit(f"[FAIL] construction 원본에서 패턴 못 찾음(원본 변경 시 스크립트 갱신): {old[:60]}")
        html = html.replace(old, new)
    out = DOCS / "construction"
    (out / "assets").mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(html, encoding="utf-8")
    shutil.copy2(PUBLIC / "construction-ai" / "assets" / "84a-type-clean.png", out / "assets" / "84a-type-clean.png")

def write_static():
    (DOCS / "_assets").mkdir(parents=True, exist_ok=True)
    shutil.copy2(PUBLIC / "construction-ai" / "assets" / "docenty-logo.png", DOCS / "_assets" / "docenty-logo.png")
    for css in ("docenty-style.css", "pde-bridge.css"):
        shutil.copy2(PUBLIC / "assets" / css, DOCS / "_assets" / css)
    (DOCS / "robots.txt").write_text("User-agent: *\nDisallow: /\n", encoding="utf-8")
    (DOCS / ".nojekyll").write_text("", encoding="utf-8")
    # 리포 루트(…/sales-landing/) 접속 시 404 방지 — 건설 랜딩으로 리다이렉트 (UTM 쿼리 보존)
    (DOCS / "index.html").write_text(
        '<!DOCTYPE html><html lang="ko"><head><meta charset="UTF-8">'
        '<meta name="robots" content="noindex, nofollow">'
        '<script>location.replace("./construction/" + location.search);</script>'
        '<meta http-equiv="refresh" content="0; url=./construction/">'
        '<title>Docenty</title></head><body></body></html>\n', encoding="utf-8")
    # 콜드메일 삽입 이미지(Gmail은 로컬 경로 못 읽음 → 여기서 호스팅, 메일 HTML이 절대 URL 참조)
    mail_dir = DOCS / "_assets" / "mail"
    mail_dir.mkdir(parents=True, exist_ok=True)
    coldmail = HERE.parent / "_work" / "05_콜드메일"
    for img in ("hero_landing_260714.png", "cm13_landing_full.png"):
        src = coldmail / img
        if src.exists():
            shutil.copy2(src, mail_dir / img)
    for domain in ("interior", "hospital"):
        d = DOCS / domain
        d.mkdir(parents=True, exist_ok=True)
        (d / "README.md").write_text(f"# {domain} — 랜딩 자리 (미배포)\n\n랜딩 제작 후 sync_to_docs.py에 변환 함수를 추가하고 index.html을 배치한다.\n", encoding="utf-8")

write_static()
transform_construction()
print("[OK] docs/ 동기화 완료:")
for p in sorted(DOCS.rglob("*")):
    if p.is_file():
        print("  ", p.relative_to(DOCS).as_posix(), f"({p.stat().st_size:,}B)")
