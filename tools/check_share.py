"""공유 미리보기 점검: public/ 안의 공유 페이지와 OG 이미지를 검사합니다.

사용법(저장소 루트에서):  python tools/check_share.py
검사 항목
- 공유 페이지(c/, p/, notice, privacy, contact)에 og:title, og:description, og:image, og:url, canonical, twitter:card가 있는지
- og:image 파일이 실제로 있고, PNG 크기가 1200x630인지
- og:url과 canonical이 같은지
- 제목 60자 이하, 설명 50~160자
- sitemap.xml의 주소 수와 실제 파일이 맞는지
카카오톡·트위터 실제 미리보기는 배포 후 직접 확인해야 합니다.
"""
import pathlib, re, struct, sys, html
from urllib.parse import urlparse

ROOT = pathlib.Path(__file__).resolve().parent.parent
PUB = ROOT / "public"

def meta(s, prop):
    m = re.search(r'<meta\s+(?:property|name)="%s"\s+content="([^"]*)"' % re.escape(prop), s)
    if not m:
        m = re.search(r'<meta\s+content="([^"]*)"\s+(?:property|name)="%s"' % re.escape(prop), s)
    return html.unescape(m.group(1)) if m else None

def canonical(s):
    m = re.search(r'<link\s+rel="canonical"\s+href="([^"]*)"', s)
    return m.group(1) if m else None

def png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", head[16:24])

pages = []
for p in PUB.rglob("index.html"):
    rel = p.relative_to(PUB).as_posix()
    if rel.startswith(("c/", "p/", "notice/", "privacy/", "contact/")) or rel == "index.html":
        pages.append((rel, p))

problems = []
warnings = []
checked = 0
for rel, path in sorted(pages):
    s = path.read_text(encoding="utf-8")
    checked += 1
    title, desc, img, url, twc = (meta(s, "og:title"), meta(s, "og:description"),
                                  meta(s, "og:image"), meta(s, "og:url"), meta(s, "twitter:card"))
    can = canonical(s)
    for name, v in [("og:title", title), ("og:description", desc), ("og:image", img),
                    ("og:url", url), ("twitter:card", twc), ("canonical", can)]:
        if not v:
            problems.append(f"{rel}: {name} 없음")
    if title and len(title) > 60:
        problems.append(f"{rel}: 제목 {len(title)}자 (60자 이하 권장)")
    if desc and not (50 <= len(desc) <= 160):
        warnings.append(f"{rel}: 설명 {len(desc)}자 (50~160자 권장, 스포일러 카드는 의도적으로 짧음)")
    if url and can and url != can:
        problems.append(f"{rel}: og:url과 canonical 다름")
    if img:
        ip = PUB / urlparse(img).path.lstrip("/")
        if not ip.exists():
            problems.append(f"{rel}: og:image 파일 없음 ({urlparse(img).path})")
        else:
            size = png_size(ip)
            if size != (1200, 630):
                problems.append(f"{rel}: og:image 크기 {size} (1200x630 필요)")

sm = PUB / "sitemap.xml"
if sm.exists():
    locs = re.findall(r"<loc>([^<]+)</loc>", sm.read_text(encoding="utf-8"))
    missing = []
    for loc in locs:
        path = urlparse(loc).path
        f = PUB / path.lstrip("/") / "index.html" if path.endswith("/") else PUB / path.lstrip("/")
        if not f.exists():
            missing.append(path)
    print(f"sitemap 주소 {len(locs)}개")
    if missing:
        problems.append(f"sitemap에 있으나 파일 없음 {len(missing)}건: {missing[:5]}")
else:
    problems.append("sitemap.xml 없음")

print(f"검사한 페이지 {checked}개")
if warnings:
    print(f"\n경고 {len(warnings)}건 (설명 길이)")
if problems:
    print(f"\n문제 {len(problems)}건")
    for p in problems[:50]: print(" -", p)
    sys.exit(1)
print("모두 통과")
