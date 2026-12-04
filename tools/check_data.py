"""해석 데이터 검증: 앱에 실리는 카드 83장의 문장을 점검합니다.

사용법(저장소 루트에서):  python tools/check_data.py
오류(종료 코드 1)
- 필수 필드 누락, 정방향/역방향 문장 개수 이상
- 행동(a)이 없거나 한 문장이 아님, 60자 초과
- 이모지, 느낌표, 점수·확률(%), 단정 표현(무조건 등)
- 진행도(lv)보다 높은 단계의 카드 이름·용어가 본문에 나옴(스포일러)
경고(종료 코드에 영향 없음)
- 반드시, 꼭, 나쁜 일처럼 문맥을 보고 판단해야 하는 표현
"""
import json, pathlib, re, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / "prototype" / "index.html").read_text(encoding="utf-8")
CARDS, _ = json.JSONDecoder().raw_decode(src[src.index("const CARDS = ") + len("const CARDS = "):])

ERR_PAT = [(r"[\U0001F300-\U0001FAFF☀-➿]", "이모지"), (r"!", "느낌표"), (r"\d+\s*%|퍼센트|확률", "점수·확률"),
           (r"무조건|틀림없이|100\s*%", "단정 표현")]
WARN_PAT = [(r"반드시", "반드시"), (r"꼭 ", "꼭"), (r"나쁜 일|불행|저주|재앙", "공포 표현"), (r"실패합니다|망합니다", "단정적 실패")]
# 이름이 아닌 용어는 따로 등급을 붙인다
TERM_LV = {"하데스": 2, "조디아크": 2, "하이델린": 2, "원초세계": 2, "제1세계": 2, "아모로트": 2, "14인 위원회": 2,
           "아젬": 3, "메테온": 3, "라비린토스": 3}
name_lv = {c["name"]: c["lv"] for c in CARDS if c["lv"] > 0}
for k, v in TERM_LV.items():
    name_lv.setdefault(k, v)

def texts(c):
    out = []
    for grp in ("up", "rev"):
        for i, x in enumerate(c.get(grp, [])):
            out.append((f"{grp}[{i}].t", x.get("t", "")))
            out.append((f"{grp}[{i}].a", x.get("a", "")))
    for tk, tv in (c.get("topics") or {}).items():
        for d, t in tv.items():
            out.append((f"topics.{tk}.{d}", t))
    out.append(("myth", c.get("myth", "")))
    return out

errors, warns = [], []
need = ["id", "name", "role", "kind", "lv", "up", "rev", "topics", "kw", "myth"]
for c in CARDS:
    cid = c.get("id", "?")
    for k in need:
        if c.get(k) in (None, "", [], {}):
            errors.append(f"{cid}: 필드 {k} 없음")
    n_up, n_rev = len(c.get("up", [])), len(c.get("rev", []))
    if (n_up, n_rev) not in ((3, 3), (2, 2)):
        errors.append(f"{cid}: 정/역방향 문장 수 {n_up}/{n_rev}")
    for path, t in texts(c):
        if not t:
            errors.append(f"{cid}.{path}: 비어 있음"); continue
        for pat, label in ERR_PAT:
            if re.search(pat, t): errors.append(f"{cid}.{path}: {label} — {t[:40]}")
        for pat, label in WARN_PAT:
            if re.search(pat, t): warns.append(f"{cid}.{path}: {label} — {t[:50]}")
        for term, lv in name_lv.items():
            if lv > c["lv"] and term in t and term != c["name"]:
                errors.append(f"{cid}.{path}: 스포일러 의심 '{term}'(lv{lv}) 가 lv{c['lv']} 카드 본문에 있음")
        if path.endswith(".a"):
            if len(t) > 60: errors.append(f"{cid}.{path}: 행동이 {len(t)}자 (60자 이하)")
            if len(re.findall(r"[.?]\s", t + " ")) > 1: errors.append(f"{cid}.{path}: 행동이 한 문장이 아님 — {t}")
            if not t.rstrip().endswith((".", "요", "다")) : warns.append(f"{cid}.{path}: 행동 끝맺음 확인 — {t}")

print(f"카드 {len(CARDS)}장 검사, 종류 {dict(Counter(c['kind'] for c in CARDS))}")
if warns:
    print(f"\n경고 {len(warns)}건")
    for w in warns[:60]: print(" ~", w)
if errors:
    print(f"\n오류 {len(errors)}건")
    for e in errors[:80]: print(" -", e)
    sys.exit(1)
print("\n오류 없음")
