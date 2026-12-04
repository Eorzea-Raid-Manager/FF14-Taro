"""공유용 정적 페이지와 미리보기 이미지를 만드는 스크립트.

사용법(저장소 루트에서):  python tools/gen_share.py
- prototype/index.html 을 public/index.html 로 복사하면서 주소와 OG 태그를 채웁니다.
- 카드마다 public/c/<id>/index.html 과 public/og/<id>.png(1200x630)를 만듭니다.
- 궁합 링크용으로 public/p/<월>-<월>/index.html 78쪽과 og/p-<월>-<월>.png 를 만듭니다(신 이름과 원소만 쓰므로 스포일러 없음).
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
(PUB / "p").mkdir(parents=True, exist_ok=True)
(PUB / "app").mkdir(parents=True, exist_ok=True)
LANDING = ROOT / "landing" / "index.html"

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
FONT_LINKS = re.compile(r'<link rel="preconnect" href="https://fonts\.g[^>]*>\s*|<link href="https://fonts\.googleapis\.com[^>]*>')
page = FONT_LINKS.sub("", src)
page = page.replace("<!--OG-->", home + '\n<link rel="stylesheet" href="/fonts/fonts.css">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">').replace('const SITE_URL = "";', f'const SITE_URL = "{SITE}";')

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
<div class=b>별의 기록원 · 팬 제작 비상업 콘텐츠</div>"""

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(SRC.resolve().as_uri())
    data = pg.evaluate("""() => CARDS.map(c => ({id:c.id,name:c.name,role:c.role,major:c.major,num:c.num,lv:c.lv,el:c.el,kind:c.kind,myth:c.myth,
        kw:c.kw.up, kwr:c.kw.rev, t0:c.up[0].t, a0:c.up[0].a, svg: medallion(c).replace(/currentColor/g, EL[c.el].color)}))""")
    back = pg.evaluate("""() => '<svg viewBox="0 0 200 330" fill="none" stroke="#b79a5c" stroke-width="1">'+backArt(100,165,62,true)+'</svg>'""")
    colors = pg.evaluate("() => Object.fromEntries(Object.entries(EL).map(([k,v])=>[k,v.color]))")
    def shot(name, **kw):
        pg.set_content(OG_HTML % kw); pg.wait_for_timeout(150)
        pg.screenshot(path=str(PUB / "og" / name))
    for c in data:
        if c["lv"] == 0:
            shot(f"{c['id']}.png", c=colors[c["el"]], svg=c["svg"], n=(c["num"] or c["major"]), h=c["name"], r=(c["role"] if c["kind"] in ("minor","primal") else f"{c['role']} · {c['major']}"), k=" · ".join(c["kw"]))
    shot("spoiler.png", c="#b79a5c", svg=back.replace("viewBox=\"0 0 200 330\"", "viewBox=\"0 20 200 290\""), n="?", h="스포일러가 포함된 카드", r="이야기를 어디까지 보셨나요?", k="진행도에 맞춰 열립니다")
    shot("default.png", c="#b79a5c", svg=back.replace("viewBox=\"0 0 200 330\"", "viewBox=\"0 20 200 290\""), n="TWELVE TAROT", h="별의 기록원", r="파이널판타지14 팬 제작 · 비상업 · 무료", k="오늘의 카드 · 내 수호신 · 궁합")
    gods = pg.evaluate("""() => gods.map(c => ({m:c.month,id:c.id,role:c.role,num:c.num,name:c.name,el:c.el,svg: medallion(c).replace(/currentColor/g, EL[c.el].color)}))""")
    compat = pg.evaluate("() => COMPAT")
    ELKO = pg.evaluate("() => Object.fromEntries(Object.entries(EL).map(([k,v])=>[k,v.label]))")
    PAIR_HTML = """<!doctype html><meta charset=utf-8><style>
html,body{margin:0;width:1200px;height:630px;background:#0d1117;color:#e8e3d4;font-family:"Noto Sans CJK KR",sans-serif}
.f{position:absolute;inset:24px;border:2px solid #b79a5c}.f::after{content:"";position:absolute;inset:8px;border:1px solid rgba(183,154,92,.28)}
.a,.b2{position:absolute;top:60px;width:240px;height:240px}.a{left:260px;color:%(c1)s}.b2{right:260px;color:%(c2)s}.a svg,.b2 svg{width:100%%;height:100%%}
.x{position:absolute;left:0;right:0;top:140px;text-align:center;font:400 54px "Noto Serif CJK KR",serif;color:#b79a5c}
.nm{position:absolute;top:312px;width:360px;text-align:center;font:600 32px "Noto Serif CJK KR",serif}.n1{left:200px}.n2{right:200px}
.l{position:absolute;top:362px;width:360px;text-align:center;font-size:22px;color:#8d919b}.l1{left:200px}.l2{right:200px}
.t{position:absolute;left:0;right:0;top:430px;text-align:center}
.ty{font:600 24px "Noto Serif CJK KR",serif;color:#b79a5c;letter-spacing:.3em}
h1{font:600 56px/1.2 "Noto Serif CJK KR",serif;margin:8px 0 0}
.b{position:absolute;left:0;right:0;bottom:44px;text-align:center;font-size:22px;color:#8d919b}
</style><div class=f></div><div class=a>%(s1)s</div><div class=b2>%(s2)s</div><div class=x>×</div>
<div class="nm n1">%(n1)s</div><div class="nm n2">%(n2)s</div><div class="l l1">%(l1)s</div><div class="l l2">%(l2)s</div>
<div class=t><div class=ty>%(ty)s</div><h1>%(h)s</h1></div><div class=b>별의 기록원 · 팬 제작 비상업 콘텐츠</div>"""
    pairs_meta = []
    for i in range(1, 13):
        for j in range(i, 13):
            A, B = gods[i-1], gods[j-1]
            pr = next(p for p in compat["pairs"] if {p["a"], p["b"]} == {A["el"], B["el"]})
            t = compat["types"][pr["type"]]
            pg.set_content(PAIR_HTML % dict(c1=colors[A["el"]], c2=colors[B["el"]], s1=A["svg"], s2=B["svg"], n1=A["name"], n2=B["name"],
                l1=ELKO[A["el"]], l2=ELKO[B["el"]], ty=t["label"], h=t["title"]))
            pg.wait_for_timeout(80)
            pg.screenshot(path=str(PUB / "og" / f"p-{i}-{j}.png"))
            pairs_meta.append((i, j, A["name"], B["name"], t["label"], t["title"], pr["flavor"]))
    b.close()

(PUB / "app" / "index.html").write_text(page, encoding="utf-8")
ELC = {"얼음": "#a9cbd6", "물": "#7fa6c4", "바람": "#9fc2a4", "번개": "#d9c46a", "불": "#cf7a55", "땅": "#a98f6a"}
rows = "".join(f'<li><a href="/app/?c={x["id"]}" style="--c:{ELC.get(ELKO[x["el"]], "#b69a65")}"><span class="mo">{n:02d}</span><strong>{html.escape(x["name"])}</strong><small>{html.escape(x["role"])}</small><span class="el">{html.escape(ELKO[x["el"]])}</span></a></li>' for n, x in enumerate(gods, 1))
land = LANDING.read_text(encoding="utf-8").replace("<!--GODS-->", rows).replace("<!--OG-->", home)
(PUB / "index.html").write_text(land, encoding="utf-8")
DETAIL_CSS = """:root{--night:#101522;--ink:#e8e0d0;--dim:#8a8f9b;--brass:#b69a65;--line:rgba(182,154,101,.28)}
*{box-sizing:border-box}body{margin:0;background:var(--night);color:var(--ink);font:18px/1.8 "Noto Serif KR","Nanum Myeongjo",serif}
main{max-width:34em;margin:0 auto;padding:48px 22px 64px}
.k{color:var(--brass);font-size:14px;letter-spacing:.14em;margin:0 0 8px}
h1{font-size:34px;line-height:1.25;margin:0 0 4px;font-weight:600}
.r{color:var(--dim);margin:0 0 22px;font-size:16px}
.kw{color:var(--brass);margin:0 0 22px;font-size:16px}
.b{margin:0 0 20px}
.a{margin:0 0 26px;padding:12px 0 12px 16px;border-left:3px solid var(--brass)}
.n{color:var(--dim);font-size:15px;margin:0 0 32px}
.go{display:inline-block;background:var(--brass);color:var(--night);text-decoration:none;padding:13px 26px;font-size:17px}
.go:focus-visible,.h:focus-visible{outline:2px solid var(--ink);outline-offset:3px}
.h{color:var(--dim);margin-left:18px;font-size:15px}
footer{margin-top:44px;padding-top:16px;border-top:1px solid var(--line);color:var(--dim);font-size:13px;line-height:1.6}"""
for c in data:
    spoiler = c["lv"] > 0
    if not spoiler:
        kind = c["num"] or c["major"]
        title = f"{c['name']}, {c['role']} · {cfg['siteName']}"
        desc = short(c["myth"])
        img = f"{SITE}/og/{c['id']}.png"
        url = f"{SITE}/c/{c['id']}/"
        d = PUB / "c" / c["id"]; d.mkdir(parents=True, exist_ok=True)
        e = html.escape
        (d / "index.html").write_text(f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
{og_tags(title, desc, img, url)}
<link rel="stylesheet" href="/fonts/fonts.css">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>{DETAIL_CSS}</style>
</head><body><main>
<p class="k">{e(str(kind))}</p>
<h1>{e(c['name'])}</h1>
<p class="r">{e(c['role'])}</p>
<p class="kw">{e(' · '.join(c['kw']))}</p>
<p class="b">{e(c['t0'])}</p>
<p class="a">{e(c['a0'])}</p>
<p class="n">위 글은 정방향 해석의 한 예입니다. 카드를 직접 뽑으면 방향과 문장이 달라집니다.</p>
<a class="go" id="go" href="/app/?c={c['id']}">앱에서 이 카드 열기</a><a class="h" href="/">처음으로</a>
<footer>별의 기록원은 파이널판타지14 팬이 만든 비상업 콘텐츠이며 스퀘어 에닉스와 무관합니다.</footer>
</main>
<script>
// 공유받은 리딩(?r=&v=)은 앱에서 같은 문장으로 열어 줍니다
var q = location.search.replace(/^\\?/, "");
if (/(^|&)(r|v)=/.test(q)) location.replace("/app/?c={c['id']}&" + q);
</script></body></html>
""", encoding="utf-8")
        continue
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
</head><body><p>별의 기록원으로 이동합니다. 이동하지 않으면 <a id="go" href="/">여기</a>를 누르세요.</p>
<script>
var q = location.search.replace(/^\\?/, "");
var to = "/app/?c={c['id']}" + (q ? "&" + q : "");
document.getElementById("go").href = to;
location.replace(to);
</script></body></html>
""", encoding="utf-8")
for i, j, na, nb, lab, ti, fl in pairs_meta:
    title = f"{na} × {nb} 궁합 · {lab}, {ti} · {cfg['siteName']}"
    desc = f"{fl} 열두 신 타로에서 두 수호신의 관계를 확인해 보세요."
    d = PUB / "p" / f"{i}-{j}"; d.mkdir(parents=True, exist_ok=True)
    (d / "index.html").write_text(f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
{og_tags(title, desc, f"{SITE}/og/p-{i}-{j}.png", f"{SITE}/p/{i}-{j}/")}
<meta name="robots" content="noindex">
<style>body{{margin:0;background:#0d1117;color:#e8e3d4;font:16px/1.7 "Noto Sans KR","Malgun Gothic",sans-serif;display:grid;place-items:center;min-height:100vh}}a{{color:#b79a5c}}</style>
</head><body><p>별의 기록원으로 이동합니다. 이동하지 않으면 <a href="/app/?compat={i}-{j}">여기</a>를 누르세요.</p>
<script>location.replace("/app/?compat={i}-{j}");</script></body></html>
""", encoding="utf-8")
print("완료:", len(data), "장,", len(pairs_meta), "궁합,", SITE)


# ---- 후처리: canonical, 안내 페이지 OG, sitemap, robots ----
import re as _re
SITE_URL = SITE
def _url(rel):
    return SITE_URL + "/" + ("" if rel == "index.html" else rel[: -len("index.html")])
LEGAL = {
    "notice/index.html": ("팬 제작 고지 · 별의 기록원", "별의 기록원은 파이널판타지14 팬이 만든 비상업 비공식 서비스입니다. 저작권·상표 표기와 이용 안내."),
    "privacy/index.html": ("개인정보 처리방침 · 별의 기록원", "생일과 뽑은 결과를 서버에 저장하지 않는 서비스입니다. 기기 안에서만 처리하는 정보와 운영자 안내."),
    "contact/index.html": ("문의 · 별의 기록원", "별의 기록원 운영자에게 문의하는 방법을 안내합니다."),
}
for f in sorted(PUB.glob("**/index.html")):
    rel = f.relative_to(PUB).as_posix()
    t = f.read_text(encoding="utf-8"); add = ""
    if 'rel="canonical"' not in t:
        add += f'<link rel="canonical" href="{_url(rel)}">'
    if rel in LEGAL and 'property="og:title"' not in t:
        ti, de = LEGAL[rel]
        add += (f'<meta property="og:type" content="website"><meta property="og:site_name" content="별의 기록원">'
                f'<meta property="og:title" content="{ti}"><meta property="og:description" content="{de}">'
                f'<meta property="og:url" content="{_url(rel)}"><meta property="og:image" content="{SITE_URL}/og/default.png">'
                f'<meta name="twitter:card" content="summary_large_image">')
    if add:
        f.write_text(t.replace("</head>", add + "</head>", 1), encoding="utf-8")
urls = ["index.html", "app/index.html", "notice/index.html", "privacy/index.html", "contact/index.html"]
urls += [f"c/{c['id']}/index.html" for c in data if c["lv"] == 0]
(PUB / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{_url(u)}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
(PUB / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
print("후처리 완료: canonical, 안내 OG, sitemap", len(urls))
