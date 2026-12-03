"""공유용 정적 페이지와 미리보기 이미지를 만드는 스크립트.

사용법(저장소 루트에서):  python tools/gen_share.py
- prototype/index.html 을 public/index.html 로 복사하면서 주소와 OG 태그를 채웁니다.
- 카드마다 public/c/<id>/index.html 과 public/og/<id>.png(1200x630)를 만듭니다.
- 스포일러 카드(lv>=1)는 이름 대신 공통 이미지(og/spoiler.png)를 씁니다.
- 필요한 것: python3, playwright(chromium), 한글 글꼴(Noto CJK 등)
"""
import json, html, pathlib, re
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
cfg = json.loads((ROOT / "tools" / "site.json").read_text(encoding="utf-8"))
SITE = cfg["siteUrl"].rstrip("/")
SRC = ROOT / "prototype" / "index.html"
if not SRC.exists():
    SRC = ROOT / "public" / "index.html"
PUB = ROOT / "public"
(PUB / "og").mkdir(parents=True, exist_ok=True)
(PUB / "c").mkdir(parents=True, exist_ok=True)

def og_tags(title, desc, image, url):
    t, d = html.escape(title, True), html.escape(desc, True)
    return (f'<meta name="description" content="{d}">\n'
            f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="{html.escape(cfg["siteName"],True)}">\n'
            f'<meta property="og:title" content="{t}">\n<meta property="og:description" content="{d}">\n'
            f'<meta property="og:image" content="{image}">\n<meta property="og:url" content="{url}">\n'
            f'<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="{t}">\n'
            f'<meta name="twitter:description" content="{d}">\n<meta name="twitter:image" content="{image}">')

def short(t, n=110):
    out = ""
    for part in [x for x in t.replace("다. ", "다.|").split("|") if x]:
        if len(out) + len(part) > n and out: break
        out += (" " if out else "") + part
    return out

src = SRC.read_text(encoding="utf-8")
home = og_tags(cfg["siteName"], cfg["description"], f"{SITE}/og/default.png", f"{SITE}/")
page = src.replace("<!--OG-->", home).replace('const SITE_URL = "";', f'const SITE_URL = "{SITE}";')

OG_HTML = """<!doctype html><meta charset=utf-8><style>
html,body{margin:0;width:1200px;height:630px;background:#0d1117;color:#e8e3d4;font-family:"Noto Sans CJK KR",sans-serif}
.f{position:absolute;inset:24px;border:2px solid #b79a5c}.f::after{content:"";position:absolute;inset:8px;border:1px solid rgba(183,154,92,.28)}
.art{position:absolute;left:90px;top:95px;width:440px;height:440px;color:%(c)s}.art svg{width:100%%;height:100%%}
.t{position:absolute;left:600px;right:80px;top:150px}
.n{font:600 26px "Noto Serif CJK KR",serif;color:#b79a5c;letter-spacing:.3em}
h1{font:600 84px/1.15 "Noto Serif CJK KR",serif;margin:18px 0 12px;word-break:keep-all}
.r{font-size:34px;color:#8d919b}.k{font-size:28px;color:%(c)s;margin-top:26px}
.b{position:absolute;left:600px;bottom:70px;font-size:24px;color:#8d919b}
</style><div class=f></div><div class=art>%(svg)s</div>
<div class=t><div class=n>%(n)s</div><h1>%(h)s</h1><div class=r>%(r)s</div><div class=k>%(k)s</div></div>
<div class=b>열두 신 타로 · 팬 제작 비상업 콘텐츠</div>"""

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(SRC.resolve().as_uri())
    data = pg.evaluate("""() => CARDS.map(c => ({id:c.id,name:c.name,role:c.role,major:c.major,num:c.num,lv:c.lv,el:c.el,myth:c.myth,
        kw:c.kw.up, svg: medallion(c).replace(/currentColor/g, EL[c.el].color)}))""")
    back = pg.evaluate("""() => '<svg viewBox="0 0 200 330" fill="none" stroke="#b79a5c" stroke-width="1">'+backArt(100,165,62,true)+'</svg>'""")
    colors = pg.evaluate("() => Object.fromEntries(Object.entries(EL).map(([k,v])=>[k,v.color]))")
    def shot(name, **kw):
        pg.set_content(OG_HTML % kw); pg.wait_for_timeout(150)
        pg.screenshot(path=str(PUB / "og" / name))
    for c in data:
        if c["lv"] == 0:
            shot(f"{c['id']}.png", c=colors[c["el"]], svg=c["svg"], n=c["num"], h=c["name"], r=f"{c['role']} · {c['major']}", k=" · ".join(c["kw"]))
    shot("spoiler.png", c="#b79a5c", svg=back.replace("viewBox=\"0 0 200 330\"", "viewBox=\"0 20 200 290\""), n="?", h="스포일러가 포함된 카드", r="이야기를 어디까지 보셨나요?", k="진행도에 맞춰 열립니다")
    shot("default.png", c="#b79a5c", svg=back.replace("viewBox=\"0 0 200 330\"", "viewBox=\"0 20 200 290\""), n="TWELVE", h="열두 신 타로", r="파이널판타지14 팬 제작 · 비상업 · 무료", k="오늘의 카드와 내 수호신")
    b.close()

(PUB / "index.html").write_text(page, encoding="utf-8")
for c in data:
    spoiler = c["lv"] > 0
    title = (f"스포일러가 포함된 카드 · {cfg['siteName']}" if spoiler else f"{c['name']}, {c['role']} · {cfg['siteName']}")
    desc = ("이야기를 어디까지 보셨나요? 진행도에 맞춰 열리는 카드입니다." if spoiler else short(c["myth"]))
    img = f"{SITE}/og/{'spoiler' if spoiler else c['id']}.png"
    url = f"{SITE}/c/{c['id']}/"
    d = PUB / "c" / c["id"]; d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
{og_tags(title, desc, img, url)}
<meta name="robots" content="noindex">
<style>body{{margin:0;background:#0d1117;color:#e8e3d4;font:16px/1.7 "Noto Sans KR","Malgun Gothic",sans-serif;display:grid;place-items:center;min-height:100vh}}a{{color:#b79a5c}}</style>
</head><body><p>열두 신 타로로 이동합니다. 이동하지 않으면 <a id="go" href="/">여기</a>를 누르세요.</p>
<script>
var q = location.search.replace(/^\\?/, "");
var to = "/?c={c['id']}" + (q ? "&" + q : "");
document.getElementById("go").href = to;
location.replace(to);
</script></body></html>
""", encoding="utf-8")
print("완료:", len(data), "장,", SITE)
