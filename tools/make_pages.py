# -*- coding: utf-8 -*-
"""원본 그림마다 구조 분해 페이지(prompts/src_NNN.html)를 만든다.

    python3 tools/make_pages.py <drawing_lab_prompt_design_00 폴더> <원본 그림 폴더> [<원본 폴더2> ...]

열 가지: 포즈(관절점) · 카메라 위치 · 구도 · 배경 · 헤어 · 의상과 분위기 · 신체 비율 · 피부색 비율 · 감정 · 화풍
+ 구조화된 프롬프트(실제로 돌린 줄 그대로, 공통 수위 기준선은 {{BASELINE}}·{{LOW_ANGLE}}로 가림 → 관리자 보기에서 채움)
+ 로컬 생성 결과 컷(라벨 표시)
원본 그림 자체는 싣지 않는다. 피부색 비율은 원본에서 계산한 숫자만 싣는다."""
import csv, html, json, math, os, re, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAB, SRCS = sys.argv[1], sys.argv[2:]
SITE = "https://adminmrobo.github.io/drawing_lab_prompt_design_00/"
E = html.escape
HIDE = {"312", "331", "342", "424", "160", "161", "162", "477"} | {str(i) for i in range(493, 518)}
NM = {"haru": "하루", "sia": "시아", "moa": "모아", "teacher": "작화선생"}
BASE_START = ("All characters are adults", "Broadcast-safe", "School-look fashion", "Cosplay-style", "Swimwear")
LOWQ = re.compile(r"; even from this low angle nothing is visible under the skirt or dress \([^)]*\)")
SHOT = {"bust": "가슴 위", "waist": "허리 위", "thigh": "허벅지 위", "knee": "무릎 위", "full": "전신", "long": "롱(배경 넓게)"}
AGE = {"t": "10대풍 차림(스쿨룩) — 성인 20대로", "y": "20대 캐주얼", "a": "30대 이상 정장·오피스"}
FIX = {"haru": "정수리 번 2개 + 앞머리 가운데 남색 줄 유지", "sia": "흑발, 머리 장식 없음", "moa": "흰 프릴 머리띠 + 왼쪽 귀 흰 리본",
       "teacher": "남색 단발 유지, 왼쪽 귀 연필"}
LIMBS = [(5, 7), (7, 9), (6, 8), (8, 10), (5, 6), (5, 11), (6, 12), (11, 12), (11, 13), (13, 15), (12, 14), (14, 16), (0, 1), (0, 2), (1, 3), (2, 4), (0, 5), (0, 6)]
COL = ["#e03131", "#f76707", "#f59f00", "#fab005", "#94d82d", "#40c057", "#12b886", "#15aabf", "#228be6", "#4c6ef5", "#7950f2", "#be4bdb",
       "#e64980", "#e64980", "#868e96", "#868e96", "#adb5bd", "#adb5bd"]
TAGS = [("One |Two |Three ", "주제(인물)", "t0"), ("Local rules", "참고 그림·글자 막기", "t1"), ("Camera", "카메라(구도·앵글)", "t2"), ("Pose", "포즈", "t3"),
        ("Outfit", "의상", "t4"), ("Hair", "헤어", "t5"), ("Expression", "감정", "t6"), ("Style", "화풍·배경·소품", "t7")]


def find_src(fn):
    for d in SRCS:
        p = os.path.join(d, fn)
        if os.path.exists(p):
            return p
    return None


def skin_ratio(img, people):
    """색만으로 잰 값 / 관절점 영역 안에서 잰 값(부위별). 원본 크기 그대로 계산, 숫자만 남긴다."""
    a = np.asarray(img.convert("YCbCr")).astype(np.int16)
    Y, Cb, Cr = a[..., 0], a[..., 1], a[..., 2]
    skin = (Cr >= 138) & (Cr <= 170) & (Cb >= 80) & (Cb <= 125) & (Y > 60)
    h, w = skin.shape
    tot = h * w
    colour_only = skin.sum() / tot * 100
    if not people:
        return colour_only, None, {}
    yy, xx = np.mgrid[0:h, 0:w]
    parts = {}

    def seg(p, q, r):
        px, py = p; qx, qy = q
        dx, dy = qx - px, qy - py; L2 = dx * dx + dy * dy or 1
        t = np.clip(((xx - px) * dx + (yy - py) * dy) / L2, 0, 1)
        return (xx - (px + t * dx)) ** 2 + (yy - (py + t * dy)) ** 2 <= r * r

    union = np.zeros_like(skin)
    for k in people:
        ok = lambda i: k[i][2] > 0.3
        P = lambda i: (k[i][0], k[i][1])
        if not (ok(5) and ok(6)):
            continue
        sw = max(20.0, math.dist(P(5), P(6)))
        reg = {}
        if ok(0):
            reg["얼굴"] = (xx - k[0][0]) ** 2 + (yy - k[0][1]) ** 2 <= (0.42 * sw) ** 2
            reg["목"] = seg(P(0), ((k[5][0] + k[6][0]) / 2, (k[5][1] + k[6][1]) / 2), 0.16 * sw)
        arms = np.zeros_like(skin); hands = np.zeros_like(skin)
        for s_, e_, w_ in ((5, 7, 9), (6, 8, 10)):
            if ok(s_) and ok(e_): arms |= seg(P(s_), P(e_), 0.12 * sw)
            if ok(e_) and ok(w_): arms |= seg(P(e_), P(w_), 0.10 * sw)
            if ok(w_): hands |= (xx - k[w_][0]) ** 2 + (yy - k[w_][1]) ** 2 <= (0.16 * sw) ** 2
        reg["팔"] = arms; reg["손"] = hands
        if ok(11) and ok(12):
            poly = np.array([P(5), P(6), P(12), P(11)])
            from matplotlib.path import Path as MP
            reg["몸통"] = MP(poly).contains_points(np.c_[xx.ravel(), yy.ravel()]).reshape(h, w)
            legs = np.zeros_like(skin)
            for hp, kn, an in ((11, 13, 15), (12, 14, 16)):
                if ok(hp) and ok(kn): legs |= seg(P(hp), P(kn), 0.16 * sw)
                if ok(kn) and ok(an): legs |= seg(P(kn), P(an), 0.12 * sw)
            reg["다리"] = legs
        for n, m in reg.items():
            m = m & ~union
            parts[n] = parts.get(n, 0) + (m & skin).sum() / tot * 100
            union |= m
    inside = sum(parts.values())
    return colour_only, inside, parts


def stick_svg(pose, W, H, vw=108):
    vh = round(vw * H / W)
    sc = vw / W
    s = f'<svg viewBox="0 0 {vw} {vh}" aria-label="막대 인형"><rect width="{vw}" height="{vh}" fill="none" stroke="currentColor" stroke-opacity=".25"/>'
    for k in pose:
        for (a, b), c in zip(LIMBS, COL):
            if k[a][2] > 0.3 and k[b][2] > 0.3:
                s += f'<line x1="{k[a][0]*sc:.1f}" y1="{k[a][1]*sc:.1f}" x2="{k[b][0]*sc:.1f}" y2="{k[b][1]*sc:.1f}" stroke="{c}" stroke-width="2.4" stroke-linecap="round"/>'
        for x, y, c in k:
            if c > 0.3:
                s += f'<circle cx="{x*sc:.1f}" cy="{y*sc:.1f}" r="1.6" fill="currentColor"/>'
    return s + "</svg>", vh


def comp(pose, W, H):
    pts = [(x, y) for k in pose for x, y, c in k if c > 0.3]
    if not pts:
        return None
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    k = pose[0]
    face = (k[0][0], k[0][1]) if k[0][2] > 0.3 else (sum(xs) / len(xs), min(ys))
    col = ["왼쪽", "가운데", "오른쪽"][min(2, int(face[0] / W * 3))]
    row = ["위쪽", "가운데", "아래쪽"][min(2, int(face[1] / H * 3))]
    return dict(x0=min(xs), x1=max(xs), y0=min(ys), y1=max(ys), face=face, col=col, row=row,
                hcov=(max(ys) - min(ys)) / H * 100, wcov=(max(xs) - min(xs)) / W * 100, head=face[1] / H * 100)


def comp_svg(c, pose, W, H, vw=108):
    vh = round(vw * H / W); sc = vw / W
    s = f'<svg viewBox="0 0 {vw} {vh}" aria-label="구도 격자"><rect width="{vw}" height="{vh}" fill="none" stroke="currentColor" stroke-opacity=".3"/>'
    for x in (vw / 3, vw * 2 / 3):
        s += f'<line x1="{x:.1f}" y1="0" x2="{x:.1f}" y2="{vh}" stroke="#1d6fd8" stroke-dasharray="2 2"/>'
    for y in (vh / 3, vh * 2 / 3):
        s += f'<line x1="0" y1="{y:.1f}" x2="{vw}" y2="{y:.1f}" stroke="#1d6fd8" stroke-dasharray="2 2"/>'
    if c:
        s += f'<rect x="{c["x0"]*sc:.1f}" y="{c["y0"]*sc:.1f}" width="{(c["x1"]-c["x0"])*sc:.1f}" height="{(c["y1"]-c["y0"])*sc:.1f}" fill="none" stroke="#d9480f" stroke-width="1.2"/>'
        fx, fy = c["face"][0] * sc, c["face"][1] * sc
        s += f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="5" fill="none" stroke="#d9480f" stroke-width="1.5"/><text x="{min(fx+7, vw-18):.1f}" y="{fy:.1f}" font-size="6" fill="#d9480f">얼굴</text>'
    return s + "</svg>"


def cam_svg(yaw, pitch, shot):
    yaw, pitch = int(yaw), int(pitch)
    a = math.radians(yaw)
    cx, cy = 80 + 44 * math.sin(a), 80 + 44 * math.cos(a)
    side = "정면" if abs(yaw) < 30 else "3/4" if abs(yaw) < 70 else "옆" if abs(yaw) <= 105 else "뒤"
    ch = max(30, min(122, 92 - pitch * 1.4))
    lab = f"{abs(pitch)}° 올려다봄" if pitch < 0 else f"{pitch}° 내려다봄" if pitch > 0 else "눈높이"
    return (f'<svg viewBox="0 0 320 150" aria-label="카메라 위치 도식"><g font-size="11" fill="currentColor"><text x="10" y="14">위에서 본 모습 (옆 회전 {yaw}°)</text>'
            f'<text x="170" y="14">옆에서 본 모습 (위아래 {pitch}°)</text></g>'
            f'<circle cx="80" cy="80" r="44" fill="none" stroke="var(--line)" stroke-dasharray="3 3"/><circle cx="80" cy="80" r="9" fill="var(--ac2)"/>'
            f'<text x="72" y="60" font-size="10" fill="currentColor">인물</text><line x1="80" y1="80" x2="80" y2="128" stroke="var(--line)"/>'
            f'<text x="62" y="146" font-size="10" fill="var(--mute)">정면 0°</text><line x1="80" y1="80" x2="{cx:.1f}" y2="{cy:.1f}" stroke="var(--ac)" stroke-width="2"/>'
            f'<rect x="{cx-8:.1f}" y="{cy-5:.1f}" width="16" height="11" rx="2" fill="var(--ac)"/><text x="{min(cx+10, 140):.1f}" y="{min(cy+4, 140):.1f}" font-size="10" fill="var(--ac)">{side}</text>'
            f'<line x1="180" y1="132" x2="310" y2="132" stroke="var(--line)"/><rect x="262" y="58" width="10" height="74" rx="4" fill="var(--ac2)"/><circle cx="267" cy="50" r="8" fill="var(--ac2)"/>'
            f'<rect x="190" y="{ch-6:.1f}" width="18" height="12" rx="2" fill="var(--ac)"/><line x1="208" y1="{ch:.1f}" x2="262" y2="86" stroke="var(--ac)" stroke-width="2"/>'
            f'<text x="186" y="{ch-12 if ch > 44 else ch+22:.1f}" font-size="10" fill="var(--ac)">{lab}</text><text x="182" y="146" font-size="10" fill="var(--mute)">샷: {SHOT.get(shot, shot)}</text></svg>')


def bar(label, v, mx, unit="", color=None):
    pct = 0 if not mx else min(100, v / mx * 100)
    st = f";background:{color}" if color else ""
    return f'<div><span>{E(label)}</span><div class="bar"><i style="width:{pct:.0f}%{st}"></i></div><span>{v:.1f}{unit}</span></div>' if isinstance(v, float) else \
           f'<div><span>{E(label)}</span><div class="bar"><i style="width:{pct:.0f}%{st}"></i></div><span>{v}{unit}</span></div>'


def split_prompt(p):
    lines, meta = [], {"low_angle": False, "teacher_adult": False, "swim": False}
    based = False
    for ln in p.split("\n"):
        if ln.startswith(BASE_START):
            if ln.startswith("All characters are adults") and "late thirties" in ln:
                meta["teacher_adult"] = True
            if "Swimwear" in ln:
                meta["swim"] = True
            if not based:
                lines.append("{{BASELINE}}"); based = True
            continue
        if LOWQ.search(ln):
            meta["low_angle"] = True
            ln = LOWQ.sub("{{LOW_ANGLE}}", ln)
        lines.append(ln)
    return "\n".join(lines), meta


def pl(ln):
    if ln == "{{BASELINE}}":
        return '<div class="pl"><span class="tag t8">수위 기준선</span><code class="base">[공통 수위 기준선 — 관리자만 볼 수 있습니다]</code></div>'
    tag = ("기타", "t8")
    for pre, t, c in TAGS:
        if re.match(pre, ln):
            tag = (t, c); break
    body = E(ln).replace("{{LOW_ANGLE}}", '<span class="lock">; [낮은 앵글 수위 문장 — 관리자만]</span>')
    return f'<div class="pl"><span class="tag {tag[1]}">{tag[0]}</span><code>{body}</code></div>'


def who_of(key):
    return [w for w in key.split("_")[2:] if w in NM]


CSS = open(os.path.join(HERE, "tools", "page.css"), encoding="utf-8").read()


def page(sid, card, src, pose_d, jobs, log, groups, prev_next):
    W, H = (pose_d["w"], pose_d["h"]) if pose_d else (int(src["w"]), int(src["h"]))
    people = pose_d["people"] if pose_d else []
    g = groups["groups"].get(sid, ""); cast = groups["cast"].get(g, "")
    # 1 포즈
    if people:
        st, _ = stick_svg(people, W, H)
        pose_note = f"서버에서 뽑은 관절점 17개(사람 {len(people)}명)."
        legs = sum(1 for i in (13, 14, 15, 16) if people[0][i][2] > 0.3)
        if (card["shot"] in ("bust", "waist") and legs >= 1) or (card["shot"] == "thigh" and legs >= 3):
            pose_note += f" ⚠ {SHOT.get(card['shot'], card['shot'])} 샷인데 무릎·발목 점이 {legs}개 잡혔습니다. 화면 밖 다리를 추출이 잘못 짐작했을 수 있어 막대 인형의 아래쪽은 믿지 않는 편이 안전합니다."
        elif len(people) > int(card["p"]):
            pose_note += f" ⚠ 카드는 {card['p']}명인데 추출은 {len(people)}명을 찾았습니다. 겹친 사람·그림 속 인물을 따로 센 것일 수 있습니다."
    else:
        st = '<p class="refs">사람을 찾지 못해 막대 인형이 없습니다. 이 그림은 막대 인형 없이 글로만 자세를 건넸습니다.</p>'
        pose_note = ""
    c = comp(people, W, H) if people else None
    # 7 비율
    rat = ""
    if people:
        k = people[0]
        ok = lambda i: k[i][2] > 0.3
        d = lambda a, b: math.dist(k[a][:2], k[b][:2])
        vals = []
        if ok(5) and ok(6): vals.append(("어깨너비", d(5, 6)))
        if ok(11) and ok(12): vals.append(("엉덩이 너비", d(11, 12)))
        if ok(5) and ok(6) and ok(11) and ok(12):
            vals.append(("어깨→엉덩이", math.dist(((k[5][0] + k[6][0]) / 2, (k[5][1] + k[6][1]) / 2), ((k[11][0] + k[12][0]) / 2, (k[11][1] + k[12][1]) / 2))))
        legs = [d(11, 13) + d(13, 15) for _ in [0] if ok(11) and ok(13) and ok(15)] + [d(12, 14) + d(14, 16) for _ in [0] if ok(12) and ok(14) and ok(16)]
        if legs: vals.append(("다리(엉덩이→발목)", max(legs)))
        mx = max(v for _, v in vals) if vals else 1
        rat = '<div class="rows">' + "".join(bar(n, round(v), mx, "px") for n, v in vals) + "</div>"
        tv = dict(vals)
        notes = []
        if "어깨너비" in tv and "엉덩이 너비" in tv and tv["엉덩이 너비"]:
            notes.append(f"어깨너비 ÷ 엉덩이 너비 = <b>{tv['어깨너비']/tv['엉덩이 너비']:.2f}</b>")
        if "다리(엉덩이→발목)" in tv and "어깨→엉덩이" in tv and tv["어깨→엉덩이"]:
            notes.append(f"다리 ÷ 상체 = <b>{tv['다리(엉덩이→발목)']/tv['어깨→엉덩이']:.2f}</b> (애니풍은 보통 1.5 이상, 로우 앵글이면 더 길어짐)")
        rat += "<p>" + (" · ".join(notes) or "잘린 샷이라 다리 길이를 잴 수 없습니다.") + " 생성 그림은 기준선대로 약 7두신 성인 비율로 적습니다.</p>"
    else:
        rat = '<p class="refs">관절점이 없어 비율을 계산하지 못했습니다.</p>'
    # 8 피부색
    sk = ""
    sp = find_src(src["file"])
    if sp:
        im = Image.open(sp).convert("RGB")
        if im.size != (W, H):
            im = im.resize((W, H))
        co, inside, parts = skin_ratio(im, people)
        rows = bar("색만으로 잰 값", round(co, 1), 100, "%", "#adb5bd")
        if inside is not None:
            rows += bar("관절점 영역 안", round(inside, 1), 100, "%")
            pp = " · ".join(f"{n} {v:.1f}" for n, v in parts.items() if v >= 0.05)
            sk = f'<div class="rows">{rows}</div><p>색만으로 재면 배경·머리·옷의 살색 비슷한 색까지 잡힙니다. 얼굴·목·팔·손·몸통·다리 영역 안에서만 재면 <b>{inside:.1f}%</b>({pp}). 숫자 하나로 수위를 가를 수 없어서, 수위는 기준선과 사람의 눈으로 확인합니다.</p>'
        else:
            sk = f'<div class="rows">{rows}</div><p>관절점이 없어 영역 안 값은 계산하지 못했습니다.</p>'
    else:
        sk = '<p class="refs">원본 파일을 찾지 못해 계산하지 못했습니다.</p>'
    # 프롬프트
    tabs, panes, P, M = [], [], {}, {}
    for n, j in enumerate(jobs):
        k = j["key"]; ws = who_of(k)
        label = "·".join(NM[w] for w in ws) + (" ★배역" if cast in ws else "") + (" (nopose)" if k.endswith("nopose") else "")
        body, meta = split_prompt(j["prompt"])
        P[k], M[k] = body, meta
        r = log.get(k, {})
        refs = " · ".join(E(x) for x in j["refs"])
        tabs.append(f'<button class="tb" data-k="{k}" aria-pressed="{str(n == 0).lower()}">{E(label)}</button>')
        img = (f'<figure class="res"><img loading="lazy" src="{SITE}results/v6/img/{k}.webp" alt="{E(label)} 결과 컷">'
               f'<figcaption><span class="lb">로컬 생성 · Qwen-Image-2.1</span> {E(label)} · {r.get("seconds", "?")}초 · {E(r.get("message", ""))}</figcaption></figure>')
        panes.append(f'<div class="pane" id="p-{k}"{"" if n == 0 else " hidden"}><div class="two">{img}<div><p class="refs">참고 그림: {refs}</p>'
                     + "".join(pl(x) for x in body.split("\n")) + f'<button class="cp" data-k="{k}">프롬프트 복사</button></div></div></div>')
    cardline = lambda t, v: f"<p><small>{t}:</small> {E(v)}</p>"
    hair_rows = "".join(f"<div><span>{NM[w]}</span><span>{FIX[w]}</span></div>" for w in NM)
    pv, nx = prev_next
    nav = (f'<a href="src_{pv}.html">← src_{pv}</a>' if pv else "") + ' · <a href="../index.html">목록</a> · ' + (f'<a href="src_{nx}.html">src_{nx} →</a>' if nx else "")
    compp = (f"얼굴이 가로 <b>{c['col']}</b>, 세로 <b>{c['row']}</b> 3분의 1 구역에 있습니다. 인물(관절점 범위)이 화면 높이의 <b>{c['hcov']:.0f}%</b>, 너비의 <b>{c['wcov']:.0f}%</b>를 차지하고, 얼굴은 위에서 {c['head']:.0f}% 지점입니다."
             if c else "관절점이 없어 구도를 계산하지 못했습니다.")
    head = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>그림 한 장 구조 분해 — src_{sid}</title>
<meta name="description" content="원본 src_{sid}를 포즈·카메라 위치·구도·배경·헤어·의상과 분위기·신체 비율·피부색 비율·감정·화풍 열 가지로 나눠 읽고, 실제로 돌린 구조화된 프롬프트와 로컬 생성 결과를 함께 보여 줍니다.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Gowun+Dodum&family=Noto+Sans+KR:wght@400;700&display=swap" rel="stylesheet">
<style>{CSS}</style><script src="../assets/admin.js"></script></head><body data-root="../">"""
    return head + f"""
<header><main><p class="crumb">{nav}</p><h1>그림 한 장을 열 가지로 나눠 읽기 — src_{sid}</h1>
<p>원본 그림은 싣지 않고 분석값만 보입니다. 아래 값으로 조립한 프롬프트와 로컬 생성 결과를 함께 실었습니다.</p>
<div class="kv"><span>원본 {W}×{H}</span><span>인물 {card['p']}명</span><span>나이 느낌: {E(AGE.get(card['age'], card['age']))}</span><span>묶음: {E(groups['names'].get(g, '-'))}</span><span>배역: {NM.get(cast, '-')}</span></div></main></header>
<main><section class="grid">
<div class="c"><h2><b>1</b>포즈<span class="auto a2">관절점</span></h2>{st}<p><small>카드(영어 원문):</small> {E(card['pose'])}</p><p><small>손:</small> {E(card['hand'])}</p><small>{pose_note}</small></div>
<div class="c"><h2><b>2</b>카메라 위치<span class="auto a1">카드 값</span></h2>{cam_svg(card['yaw'], card['pitch'], card['shot'])}<p><small>빛:</small> {E(card['light'])}</p></div>
<div class="c"><h2><b>3</b>구도<span class="auto a2">관절점에서 계산</span></h2>{comp_svg(c, people, W, H)}<p>{compp}</p></div>
<div class="c"><h2><b>4</b>주변 배경<span class="auto a1">카드 값</span></h2>{cardline('배경', card['bg'])}{cardline('소품', card['props'])}{cardline('빛', card['light'])}</div>
<div class="c"><h2><b>5</b>헤어스타일<span class="auto a1">카드 값</span></h2><p><b>{E(card['hair'])}</b></p><div class="rows r2">{hair_rows}</div><small>원본에서 가져올 것: 길이·묶음·흩날림·모자 / 인물이 지킬 것: 머리색·표지</small></div>
<div class="c"><h2><b>6</b>의상과 분위기<span class="auto a1">카드 값</span></h2><p>{E(card['outfit'])}</p>{cardline('노출 수위', card['expo'])}{cardline('나이 느낌', AGE.get(card['age'], card['age']))}</div>
<div class="c"><h2><b>7</b>신체 비율<span class="auto a2">관절점에서 계산</span></h2>{rat}</div>
<div class="c"><h2><b>8</b>피부색 비율<span class="auto a2">원본에서 계산</span></h2>{sk}</div>
<div class="c"><h2><b>9</b>감정<span class="auto a1">카드 값</span></h2><p><b>{E(card['expr'])}, 세기 {E(card['pct'])}%</b> — 시선: {E(card['gaze'])}</p><div class="bar"><i style="width:{int(card['pct'] or 0)}%;background:#f08c00"></i></div><small>세기 % 기준: 08편 감정 세기 (30% 이하 은은함 · 60% 이하 분명함 · 그 이상 강함)</small></div>
<div class="c"><h2><b>10</b>화풍<span class="auto a1">카드 값</span></h2><p><b>{E(card['style'])}</b></p></div>
</section>
<section class="pr"><h2>구조화된 프롬프트와 결과 — 실제로 돌린 그대로</h2><p class="refs">위 열 가지 값이 줄마다 들어갑니다. ★배역은 묶음 옷 참고 그림을 한 장 더 받았습니다. 시드는 컷마다 같습니다.</p>
<div class="tabs" role="group" aria-label="컷 고르기">{''.join(tabs)}</div>{''.join(panes)}<p id="msg" class="refs" aria-live="polite"></p>
<details class="adm"><summary>관리자 보기</summary><form id="af"><label for="ap">관리자 암호 문구</label><input id="ap" type="password" autocomplete="off"><button class="cp" type="submit">열기</button></form><p class="refs">기준선은 암호문(admin/baseline.enc.json)으로만 저장소에 있습니다. 이 탭 안에서만 풀리고 저장되지 않습니다.</p></details></section>
<p class="nx">표시: <span class="auto a1">카드 값</span> 사람이 읽어 적은 값 · <span class="auto a2">계산</span> 관절점(서버 추출 17점)·픽셀에서 계산한 값. 카드 각도는 눈대중 값입니다. 결과 컷은 모두 로컬 생성(Qwen-Image-2.1, 비상업 연구용)입니다. <a href="{SITE}">프롬프트 설계 연구실 00 해설</a></p>
<p class="crumb">{nav}</p></main>
<script>
{{
const P={json.dumps(P, ensure_ascii=False)};const M={json.dumps(M)};
document.querySelectorAll('.tb').forEach(b=>b.addEventListener('click',()=>{{document.querySelectorAll('.tb').forEach(x=>x.setAttribute('aria-pressed',x===b));document.querySelectorAll('.pane').forEach(p=>p.hidden=p.id!=='p-'+b.dataset.k)}}));
document.querySelectorAll('.pane .cp').forEach(b=>b.addEventListener('click',async()=>{{const m=document.getElementById('msg');try{{const k=b.dataset.k;let t=P[k];const on=window.LabAdmin&&LabAdmin.on;t=on?LabAdmin.fill(t,M[k]):t.replace('{{{{LOW_ANGLE}}}}','').replace('\\n{{{{BASELINE}}}}','');await navigator.clipboard.writeText(t);m.textContent=on?'기준선까지 포함해 복사했습니다.':'복사했습니다(기준선 제외).'}}catch(e){{m.textContent='복사가 막혀 있습니다. 프롬프트를 직접 선택해 복사해 주세요.'}}}}));
document.getElementById('af').addEventListener('submit',async e=>{{e.preventDefault();const m=document.getElementById('msg');try{{await LabAdmin.tryUnlock(document.getElementById('ap').value);document.getElementById('ap').value='';m.textContent='관리자 보기를 열었습니다.'}}catch(x){{m.textContent='열지 못했습니다. 암호 문구를 확인하거나, 아직 암호문 파일이 없을 수 있습니다.'}}}});
document.addEventListener('lab-admin',()=>{{for(const k in P){{const pane=document.getElementById('p-'+k);const full=LabAdmin.fill(P[k],M[k]).split('\\n');const b=pane.querySelector('.base');if(b){{b.textContent=full.slice(-4).join('\\n');b.style.whiteSpace='pre-wrap'}}pane.querySelectorAll('.lock').forEach(x=>x.textContent=M[k].low_angle?'; '+LabAdmin.fill('{{{{LOW_ANGLE}}}}',M[k]):'')}}}});
}}
</script></body></html>"""


def main():
    cards = {c["id"]: c for c in csv.DictReader(open(os.path.join(LAB, "data", "cards.tsv"), encoding="utf-8"), delimiter="\t")}
    srcs = {r["id"][4:]: r for r in csv.DictReader(open(os.path.join(LAB, "data", "sources.csv"), encoding="utf-8"))}
    poses = json.load(open(os.path.join(LAB, "data", "v6", "poses.json"), encoding="utf-8"))
    groups = json.load(open(os.path.join(LAB, "data", "groups.json"), encoding="utf-8"))
    log = {r["key"]: r for r in csv.DictReader(open(os.path.join(LAB, "data", "v6", "log_21.csv"), encoding="utf-8-sig")) if r["status"] == "ok"}
    jobs = {}
    for l in open(os.path.join(LAB, "data", "v6", "jobs_run.jsonl"), encoding="utf-8"):
        j = json.loads(l); jobs.setdefault(j["key"].split("_")[1], []).append(j)
    ids = [i for i in sorted(cards) if i not in HIDE and i in jobs]
    os.makedirs(os.path.join(HERE, "prompts"), exist_ok=True)
    rows = []
    for n, sid in enumerate(ids):
        pn = (ids[n - 1] if n else None, ids[n + 1] if n + 1 < len(ids) else None)
        s = page(sid, cards[sid], srcs[sid], poses.get("src_" + sid), jobs[sid], log, groups, pn)
        open(os.path.join(HERE, "prompts", f"src_{sid}.html"), "w", encoding="utf-8").write(s)
        c = cards[sid]; g = groups["groups"].get(sid, "")
        rows.append((sid, groups["names"].get(g, "-"), NM.get(groups["cast"].get(g, ""), "-"), c["p"], c["shot"], c["expr"], c["style"][:40], [j["key"] for j in jobs[sid]]))
        if n % 50 == 0:
            print(n, sid)
    build_index(rows)
    print("pages", len(ids))


def build_index(rows):
    from collections import OrderedDict
    by = OrderedDict()
    for r in rows:
        by.setdefault(r[1], []).append(r)
    sec = ""
    for g, rs in by.items():
        cards = "".join(f'<a class="ic" href="prompts/src_{r[0]}.html"><img loading="lazy" src="{SITE}results/v6/img/{r[7][0]}.webp" alt=""><span><b>src_{r[0]}</b> · {E(r[2])}{" 외" if len(r[7]) > 1 else ""}<br><small>{E(SHOT.get(r[4], r[4]))} · {E(r[5])} · {E(r[6])}</small></span></a>' for r in rs)
        sec += f'<h2>{E(g)} <small>{len(rs)}장</small></h2><div class="ig">{cards}</div>'
    css = open(os.path.join(HERE, "tools", "page.css"), encoding="utf-8").read()
    s = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>그림 한 장 구조 분해 — 원본 {len(rows)}장 목록</title><link href="https://fonts.googleapis.com/css2?family=Gowun+Dodum&family=Noto+Sans+KR:wght@400;700&display=swap" rel="stylesheet">
<style>{css}.ig{{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:10px;margin:12px 0 30px}}.ic{{border:1px solid var(--line);border-radius:10px;overflow:hidden;color:inherit;text-decoration:none;font-size:13px}}.ic img{{width:100%;aspect-ratio:2/3;object-fit:cover;display:block;background:#f1f3f5}}.ic span{{display:block;padding:6px 8px}}</style></head><body>
<header><main><h1>그림 한 장을 열 가지로 나눠 읽기 — {len(rows)}장</h1><p>원본마다 포즈·카메라 위치·구도·배경·헤어·의상과 분위기·신체 비율·피부색 비율·감정·화풍을 나눠 적고, 실제로 돌린 구조화된 프롬프트와 로컬 생성 결과(<span class="lb">로컬 생성 · Qwen-Image-2.1</span>)를 함께 보입니다. 원본 그림은 싣지 않습니다. 실존 인물·광고·방송 캡처·팬아트로 보이는 원본({len(HIDE)}장)은 목록에서 뺐습니다. 공통 수위 기준선은 관리자 보기에서만 열립니다.</p>
<p><a href="{SITE}">← 프롬프트 설계 연구실 00 해설</a></p></main></header><main>{sec}</main></body></html>"""
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(s)


if __name__ == "__main__":
    main()
