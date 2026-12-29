"""Render the system-map SVGs used in the profile README.

    python3 scripts/render-system-map.py

Edit LAYERS and rerun; it writes assets/system-map{,-zh}-{dark,light}.svg.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "assets"
MONO = "'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
SERIF = "Georgia,'Iowan Old Style','Times New Roman','Songti SC','Noto Serif CJK SC',serif"

THEMES = {
    "dark": dict(bg="#0C1512", ink="#ECE7DD", mute="#85958D", rule="#22332C", accent="#6FD6A8", dot="#C4586A"),
    "light": dict(bg="#FAF6EE", ink="#17140F", mute="#7A7164", rule="#E2DAC9", accent="#1F5C3A", dot="#8C2230"),
}

LAYERS = {
    "": (
        "WHAT I BUILD, LAYER BY LAYER",
        [
            ("CONTROL PLANE", "Who may act, who approves, who remembers what.", "EnterOS"),
            ("SKILLS & RUNTIME", "What an agent can load, and when.", "Agent-Skills-Hunter  /  Auto-Evolution"),
            ("EVIDENCE", "Publish with a citation, or abstain.", "ASX Investigation Agent"),
            ("EVALUATION", "Scored by a model that never played.", "PersonaBench  /  LLM-Eval-Doc-Skill"),
            ("EDGE & SILICON", "Detect and respond next to the network card.", "FengYu"),
        ],
    ),
    "-zh": (
        "我在每一层做什么",
        [
            ("控制平面", "谁能行动，谁来审批，谁记得什么。", "EnterOS"),
            ("技能与运行时", "Agent 能加载什么，何时加载。", "Agent-Skills-Hunter  /  Auto-Evolution"),
            ("证据", "有引用才发布，否则弃答。", "ASX Investigation Agent"),
            ("评测", "由没有参与对话的模型来打分。", "PersonaBench  /  LLM-Eval-Doc-Skill"),
            ("边缘与芯片", "在网卡旁边完成检测与响应。", "风御 FengYu"),
        ],
    ),
}

CX, HALF_W, HALF_H, TOP, STEP = 196, 140, 40, 128, 96


def render(suffix: str, theme: str) -> str:
    title, rows = LAYERS[suffix]
    c = THEMES[theme]
    height = TOP + STEP * (len(rows) - 1) + 84
    alt = title + ": " + "; ".join(f"{a} - {r}" for a, _, r in rows)
    p = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="{height}" viewBox="0 0 1100 {height}" role="img" aria-labelledby="ttl">',
        f'<title id="ttl">{escape(alt)}</title>',
        f'<rect width="1100" height="{height}" fill="{c["bg"]}"/>',
        f'<text x="56" y="44" font-family="{MONO}" font-size="12" letter-spacing="3.2" fill="{c["mute"]}">{escape(title)}</text>',
        f'<line x1="56" y1="64" x2="1044" y2="64" stroke="{c["rule"]}"/>',
    ]
    # Paint the bottom plate first so upper plates sit on top of it.
    for i in reversed(range(len(rows))):
        y = TOP + STEP * i
        pts = f"{CX},{y-HALF_H} {CX+HALF_W},{y} {CX},{y+HALF_H} {CX-HALF_W},{y}"
        if i < len(rows) - 1:
            p.append(f'<line x1="{CX}" y1="{y+HALF_H}" x2="{CX}" y2="{y+STEP-HALF_H}" stroke="{c["accent"]}" stroke-dasharray="2 4"/>')
        p.append(f'<polygon points="{pts}" fill="{c["bg"]}"/>')
        p.append(f'<polygon points="{pts}" fill="{c["accent"]}" fill-opacity="{0.20-0.03*i:.2f}" stroke="{c["accent"]}" stroke-opacity="0.7"/>')
        p.append(f'<line x1="{CX+HALF_W}" y1="{y}" x2="400" y2="{y}" stroke="{c["rule"]}"/>')
        p.append(f'<circle cx="{CX+HALF_W}" cy="{y}" r="3.5" fill="{c["dot"] if i == 0 else c["accent"]}"/>')
    for i, (layer, line, repos) in enumerate(rows):
        y = TOP + STEP * i
        p.append(f'<text x="424" y="{y-20}" font-family="{MONO}" font-size="12" letter-spacing="2" fill="{c["accent"]}">{escape(layer)}</text>')
        p.append(f'<text x="424" y="{y+8}" font-family="{SERIF}" font-size="24" fill="{c["ink"]}">{escape(line)}</text>')
        p.append(f'<text x="424" y="{y+31}" font-family="{MONO}" font-size="13" fill="{c["mute"]}" xml:space="preserve">{escape(repos)}</text>')
    p.append("</svg>\n")
    return "\n".join(p)


for suffix in LAYERS:
    for theme in THEMES:
        (OUT / f"system-map{suffix}-{theme}.svg").write_text(render(suffix, theme), encoding="utf-8")
