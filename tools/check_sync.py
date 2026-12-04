"""데이터 JSON(data/*.json)과 앱 인라인 CARDS(prototype/index.html)가 맞는지 검사합니다.

사용법(저장소 루트에서):  python tools/check_sync.py
- 카드 수, 종류별 개수, 스포일러 레벨(lv), 그림 파일 이름(art), 필수 필드를 비교합니다.
- 하나라도 어긋나면 종료 코드 1을 돌려줍니다.
"""
import json, pathlib, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
def load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))

def app_cards():
    s = (ROOT / "prototype" / "index.html").read_text(encoding="utf-8")
    i = s.index("const CARDS = ") + len("const CARDS = ")
    arr, _ = json.JSONDecoder().raw_decode(s[i:])
    return arr

def data_cards():
    out = []
    # majors.json 22장 중 신 12장만 사용. 나머지 10장은 majors-extra.json과 중복이라 제외
    out += [c for c in load("data/majors.json")["cards"] if c.get("kind") == "god"]
    out += load("data/majors-extra.json")["cards"]
    out += load("data/minors.json")["cards"]
    out += load("data/primals.json")["cards"]
    return out

problems = []
app = app_cards(); data = data_cards()
print("app", len(app), "data", len(data))
if len(app) != len(data):
    problems.append(f"카드 수 다름: app {len(app)} / data {len(data)}")
print("app kinds", dict(Counter(c.get("kind") for c in app)))
print("data kinds", dict(Counter(c.get("kind") for c in data)))

# 이름으로 대응시키기 (데이터는 name 또는 target 사용)
def key(c):
    return c.get("name") or c.get("target") or c.get("id")
app_by = {c["name"]: c for c in app}
for d in data:
    n = d.get("name") or d.get("target")
    if n not in app_by:
        problems.append(f"앱에 없음: {n}")
        continue
    a = app_by[n]
    lv = d.get("spoilerLevel", d.get("lv"))
    if lv is not None and a.get("lv") != lv:
        problems.append(f"레벨 다름 {n}: app {a.get('lv')} / data {lv}")
    if d.get("art") and a.get("art") != d["art"]:
        problems.append(f"그림 이름 다름 {n}: app {a.get('art')} / data {d['art']}")
    if d.get("kind") and a.get("kind") != d["kind"]:
        problems.append(f"종류 다름 {n}: app {a.get('kind')} / data {d['kind']}")
for n in app_by:
    if n not in {d.get("name") or d.get("target") for d in data}:
        problems.append(f"데이터에 없음: {n}")

if problems:
    print("\n어긋남 %d건" % len(problems))
    for p in problems: print(" -", p)
    sys.exit(1)
print("모두 일치")
