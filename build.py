#!/usr/bin/env python3
"""
Profile README builder
----------------------
1. Edit the CONFIG block below (name, username, links, skills, projects).
2. Run:  python build.py
3. Commit README.md + the assets/ folder to your <username>/<username> repo.
"""
import html, os, textwrap

# ════════════════════════════ EDIT ONLY THIS BLOCK ════════════════════════════
CONFIG = {
    "name": "Syed Mohammed Moinuddin",
    "username": "syed-md-moin",
    "role": "Aspiring Agentic AI Engineer",
    "sub": "Final-year student  ·  LangChain  ·  FastAPI  ·  AWS Bedrock",

    "linkedin": "https://www.linkedin.com/in/syed-mohammad-moinuddin-290000293/",
    "portfolio": "",            # leave "" to hide the button

    "about": (
        "I'm a final-year student who enjoys exploring AI and building projects. "
        "I'm currently creating AI applications using LangChain, FastAPI, and AWS Bedrock. "
        "I'm especially interested in Agentic AI and how it can be used to solve real-world problems. "
        "I'm excited to learn, gain hands-on experience, and start my career in AI engineering."
    ),

    # Lines of the animated terminal: ("cmd" | "out", text)
    "terminal": [
        ("cmd", "whoami"),
        ("out", "Syed Mohammed Moinuddin · final-year student · Gen AI Developer"),
        ("cmd", "cat skills.json"),
        ("out", "{"),
        ("out", '  "framework": "LangChain",'),
        ("out", '  "backend":   "FastAPI",'),
        ("out", '  "cloud_llm": "AWS Bedrock",'),
        ("out", '  "passion":   "Agentic AI"'),
        ("out", "}"),
        ("cmd", "echo $GOAL"),
        ("out", "Ship real agentic AI products and learn from great engineers."),
    ],

    # "At a glance" strip: (big value, small label)
    "stats": [
        ("Final-Year", "Student"),
        ("Agentic AI", "Main Focus"),
        ("Bedrock", "Cloud LLMs"),
        ("FastAPI", "Backend APIs"),
    ],

    # 4 focus cards: (title, description)
    "focus": [
        ("Agentic AI", "Agents that plan, pick tools and act on goals."),
        ("LangChain", "Chains, prompts, memory and tool calling for LLM apps."),
        ("FastAPI", "Fast, typed Python APIs that serve AI to the world."),
        ("AWS Bedrock", "Managed foundation models on AWS with no servers to run."),
    ],

    # Tech stack. Only keep what you can explain in an interview!
    "stack": {
        "AI & LLM":      ["LangChain", "AWS Bedrock", "Agentic AI", "Tool Calling", "Prompt Engineering"],
        "Backend":       ["Python", "FastAPI", "SQL", "REST APIs", "Pydantic"],
        "Cloud & Tools": ["AWS", "Git", "GitHub", "VS Code"],
    },

    # Projects (your 3 repos).
    "projects": [
        {
            "title": "QueryPilot: AI Task Assistant",
            "desc": "A conversational agent that manages tasks in plain English. It picks the right tool and runs create, read, update and delete operations on SQLite.",
            "tags": ["LangChain", "LangGraph", "Streamlit"],
            "url": "https://github.com/syed-md-moin/QueryPilot-Natural-Language-to-SQL-Agent",
        },
        {
            "title": "Email Sending Agent",
            "desc": "An AI agent that understands a request in natural language and sends the email for you, handling the task end to end.",
            "tags": ["AI Agent", "Automation", "Python"],
            "url": "https://github.com/syed-md-moin/Email-Sending-Agent",
        },
        {
            "title": "Smart Search & Weather Agent",
            "desc": "An AI agent that decides when to search the web and when to fetch live weather, picking the right tool for each question.",
            "tags": ["AI Agent", "Tool Calling", "Python"],
            "url": "https://github.com/syed-md-moin/Smart-Search-Weather-Agent",
        },
    ],

    "quote": "Building agents that think, one commit at a time.",
}
# ═══════════════════════════════════════════════════════════════════════════════

# Palette
BG, CARD, LINE = "#0b0817", "#13102b", "#2a2450"
PURPLE, CYAN, PINK, TEXT, MUTED = "#8b5cf6", "#22d3ee", "#f472b6", "#ece9ff", "#9b97b8"
SANS = "'Segoe UI','Helvetica Neue',Arial,sans-serif"
MONO = "'SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"
esc = lambda s: html.escape(s, quote=True)

GRAD = f"""<linearGradient id="g" x1="0" y1="0" x2="1" y2="0">
<stop offset="0" stop-color="{PURPLE}"/><stop offset="0.55" stop-color="{PINK}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>"""

def svg(w, h, body, label, defs=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(label)}"><title>{esc(label)}</title><defs>{GRAD}{defs}</defs>{body}</svg>')

def save(name, content):
    with open(os.path.join("assets", name), "w", encoding="utf-8") as f:
        f.write(content)

# ─────────────────────────── HERO ───────────────────────────
def hero(c):
    W, H = 900, 280
    n = len(c["role"]); tw = round(n * 13.4)
    defs = f"""
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#120c2e"/><stop offset="1" stop-color="#07162e"/></linearGradient>
<filter id="blur"><feGaussianBlur stdDeviation="38"/></filter>
<clipPath id="type"><rect x="60" y="140" height="44" width="0">
<animate attributeName="width" values="0;{tw};{tw};0" keyTimes="0;0.45;0.9;1" dur="8s" repeatCount="indefinite"/></rect></clipPath>
<clipPath id="card"><rect width="{W}" height="{H}" rx="22"/></clipPath>"""
    body = f"""
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<g filter="url(#blur)">
<circle cx="170" cy="60" r="90" fill="{PURPLE}" opacity=".55"><animate attributeName="cy" values="60;120;60" dur="9s" repeatCount="indefinite"/></circle>
<circle cx="760" cy="210" r="100" fill="{CYAN}" opacity=".35"><animate attributeName="cx" values="760;690;760" dur="11s" repeatCount="indefinite"/></circle>
<circle cx="520" cy="40" r="70" fill="{PINK}" opacity=".30"><animate attributeName="cy" values="40;90;40" dur="7s" repeatCount="indefinite"/></circle>
</g>
<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="22" fill="none" stroke="{LINE}"/>
<text x="60" y="68" font-family="{MONO}" font-size="16" fill="{CYAN}">// hello, world</text>
<text x="60" y="122" font-family="{SANS}" font-size="52" font-weight="800" fill="url(#g)">{esc(c['name'])}</text>
<g clip-path="url(#type)"><text x="60" y="172" font-family="{MONO}" font-size="22" fill="{TEXT}" textLength="{tw}" lengthAdjust="spacing">{esc(c['role'])}</text></g>
<rect y="150" width="3" height="28" fill="{CYAN}"><animate attributeName="x" values="60;{60+tw};{60+tw};60" keyTimes="0;0.45;0.9;1" dur="8s" repeatCount="indefinite"/>
<animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>
<text x="60" y="228" font-family="{SANS}" font-size="16" fill="{MUTED}">{esc(c['sub'])}</text>
</g>"""
    save("hero.svg", svg(W, H, body, f"{c['name']} - {c['role']}", defs))

# ─────────────────────────── BUTTONS ───────────────────────────
def button(fname, label, color):
    w = round(len(label) * 8.6 + 58)
    body = f"""<rect x=".5" y=".5" width="{w-1}" height="35" rx="18" fill="{CARD}" stroke="{color}"/>
<circle cx="22" cy="18" r="5" fill="{color}"><animate attributeName="opacity" values="1;.3;1" dur="2.4s" repeatCount="indefinite"/></circle>
<text x="38" y="23" font-family="{SANS}" font-size="14" font-weight="600" fill="{TEXT}">{esc(label)}</text>"""
    save(fname, svg(w, 36, body, label))

# ─────────────────────────── SECTION HEADER ───────────────────────────
def header(num, title):
    W = 900
    body = f"""<text x="4" y="36" font-family="{MONO}" font-size="20" font-weight="700" fill="{CYAN}">{num:02d}</text>
<text x="46" y="36" font-family="{SANS}" font-size="24" font-weight="700" fill="{TEXT}">{esc(title)}</text>
<rect x="4" y="50" width="892" height="2" rx="1" fill="{LINE}"/>
<rect x="4" y="50" width="120" height="2" rx="1" fill="url(#g)"><animate attributeName="x" values="4;776;4" dur="6s" repeatCount="indefinite"/></rect>"""
    save(f"header-{num:02d}.svg", svg(W, 60, body, f"{num:02d} - {title}"))

# ─────────────────────────── ABOUT CARD ───────────────────────────
def identity(c):
    lines = textwrap.wrap(c["about"], 92)
    H = 50 + 28 * len(lines)
    t = "".join(f'<text x="38" y="{40+28*i}" font-family="{SANS}" font-size="17" fill="{TEXT}">{esc(l)}</text>' for i, l in enumerate(lines))
    body = f"""<rect x=".5" y=".5" width="899" height="{H-1}" rx="16" fill="{CARD}" stroke="{LINE}"/>
<rect x="0" y="16" width="5" height="{H-32}" rx="2.5" fill="url(#g)"><animate attributeName="opacity" values="1;.4;1" dur="3s" repeatCount="indefinite"/></rect>{t}"""
    save("identity.svg", svg(900, H, body, "About me"))

# ─────────────────────────── TERMINAL ───────────────────────────
def terminal(c):
    L = c["terminal"]; step = 0.8; total = 0.6 + step * len(L) + 4
    H = 84 + 26 * len(L)
    rows = ""
    for i, (kind, text) in enumerate(L):
        t = 0.6 + i * step; y = 96 + 26 * i
        k1, k2 = t / total, (t + 0.01) / total
        anim = f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{k1:.4f};{k2:.4f};0.97;1" dur="{total:.1f}s" repeatCount="indefinite"/>'
        if kind == "cmd":
            rows += f'<text x="30" y="{y}" font-family="{MONO}" font-size="15" opacity="0"><tspan fill="{CYAN}">❯ </tspan><tspan fill="{TEXT}" font-weight="700">{esc(text)}</tspan>{anim}</text>'
        else:
            rows += f'<text x="30" y="{y}" font-family="{MONO}" font-size="15" fill="#c4b5fd" xml:space="preserve" opacity="0">{esc(text)}{anim}</text>'
    body = f"""<rect x=".5" y=".5" width="899" height="{H-1}" rx="14" fill="#0a0716" stroke="{LINE}"/>
<path d="M1 14a13 13 0 0 1 13-13h872a13 13 0 0 1 13 13v26H1z" fill="#171233"/>
<circle cx="26" cy="21" r="6" fill="#ff5f57"/><circle cx="48" cy="21" r="6" fill="#febc2e"/><circle cx="70" cy="21" r="6" fill="#28c840"/>
<text x="450" y="26" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{MUTED}">~/profile — zsh</text>{rows}
<rect x="30" y="{H-26}" width="9" height="16" fill="{CYAN}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>"""
    save("terminal.svg", svg(900, H, body, "Animated terminal introducing me"))

# ─────────────────────────── STATS ───────────────────────────
def stats(c):
    cw, gap = 207, 24; out = ""
    for i, (v, l) in enumerate(c["stats"]):
        x = i * (cw + gap)
        out += f"""<g transform="translate({x},0)"><rect x=".5" y=".5" width="{cw-1}" height="109" rx="16" fill="{CARD}" stroke="{LINE}"/>
<text x="{cw/2}" y="56" text-anchor="middle" font-family="{SANS}" font-size="26" font-weight="800" fill="url(#g)">{esc(v)}</text>
<text x="{cw/2}" y="84" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{MUTED}">{esc(l.upper())}</text>
<rect x="{cw/2-20}" y="100" width="40" height="3" rx="1.5" fill="{PURPLE}"><animate attributeName="width" values="40;90;40" dur="4s" begin="{i*0.5}s" repeatCount="indefinite"/>
<animate attributeName="x" values="{cw/2-20};{cw/2-45};{cw/2-20}" dur="4s" begin="{i*0.5}s" repeatCount="indefinite"/></rect></g>"""
    save("stats.svg", svg(900, 110, out, "At a glance"))

# ─────────────────────────── FOCUS CARDS ───────────────────────────
def focus(c):
    cw, gap = 207, 24; out = ""
    cols = [PURPLE, CYAN, PINK, "#fbbf24"]
    for i, (t, d) in enumerate(c["focus"]):
        x = i * (cw + gap); col = cols[i % 4]
        desc = "".join(f'<text x="22" y="{112+20*j}" font-family="{SANS}" font-size="13.5" fill="{MUTED}">{esc(l)}</text>' for j, l in enumerate(textwrap.wrap(d, 24)))
        out += f"""<g transform="translate({x},0)"><rect x=".5" y=".5" width="{cw-1}" height="189" rx="16" fill="{CARD}" stroke="{LINE}"/>
<rect x="22" y="22" width="44" height="4" rx="2" fill="{col}"><animate attributeName="width" values="44;90;44" dur="3.6s" begin="{i*0.4}s" repeatCount="indefinite"/></rect>
<text x="22" y="62" font-family="{MONO}" font-size="14" fill="{col}">0{i+1}</text>
<text x="22" y="90" font-family="{SANS}" font-size="19" font-weight="700" fill="{TEXT}">{esc(t)}</text>{desc}</g>"""
    save("focus.svg", svg(900, 190, out, "Focus areas"))

# ─────────────────────────── STACK ───────────────────────────
def stack(c):
    cols = [PURPLE, CYAN, PINK, "#fbbf24"]; y = 6; out = ""
    for ci, (cat, items) in enumerate(c["stack"].items()):
        col = cols[ci % 4]
        out += f'<text x="4" y="{y+14}" font-family="{MONO}" font-size="13" fill="{MUTED}">{esc(cat.upper())}</text>'
        y += 26; x = 4
        for it in items:
            w = round(len(it) * 8.4 + 36)
            if x + w > 896: x = 4; y += 46
            out += f"""<g transform="translate({x},{y})"><rect x=".5" y=".5" width="{w-1}" height="35" rx="10" fill="{col}" fill-opacity=".12" stroke="{col}" stroke-opacity=".7"/>
<text x="{w/2}" y="23" text-anchor="middle" font-family="{SANS}" font-size="14" font-weight="600" fill="{TEXT}">{esc(it)}</text></g>"""
            x += w + 12
        y += 56
    save("stack.svg", svg(900, y, out, "Tech stack"))

# ─────────────────────────── PROJECT CARDS ───────────────────────────
def projects(c):
    for i, p in enumerate(c["projects"], 1):
        lines = textwrap.wrap(p["desc"], 50)[:3]
        d = "".join(f'<text x="24" y="{76+20*j}" font-family="{SANS}" font-size="14" fill="{MUTED}">{esc(l)}</text>' for j, l in enumerate(lines))
        x = 24; tags = ""
        for tg in p["tags"]:
            w = round(len(tg) * 7.6 + 24)
            tags += f'<g transform="translate({x},138)"><rect width="{w}" height="24" rx="12" fill="{PURPLE}" fill-opacity=".18"/><text x="{w/2}" y="16" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#c4b5fd">{esc(tg)}</text></g>'
            x += w + 8
        body = f"""<rect x=".5" y=".5" width="429" height="179" rx="16" fill="{CARD}" stroke="{LINE}"/>
<rect x="0" y="0" width="430" height="4" rx="2" fill="url(#g)"/>
<text x="24" y="44" font-family="{SANS}" font-size="19" font-weight="700" fill="{TEXT}">{esc(p['title'])}</text>{d}{tags}
<text x="406" y="156" text-anchor="end" font-family="{MONO}" font-size="13" fill="{CYAN}">view repo →</text>"""
        save(f"project-{i}.svg", svg(430, 180, body, p["title"]))

# ─────────────────────────── FOOTER ───────────────────────────
def footer(c):
    body = f"""<rect x=".5" y=".5" width="899" height="119" rx="18" fill="{CARD}" stroke="{LINE}"/>
<text x="450" y="58" text-anchor="middle" font-family="{SANS}" font-size="22" font-weight="700" fill="url(#g)">{esc(c['quote'])}</text>
<text x="450" y="86" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{MUTED}">thanks for stopping by — let's build something together</text>
<rect x="330" y="104" width="240" height="3" rx="1.5" fill="url(#g)"><animate attributeName="width" values="40;240;40" dur="5s" repeatCount="indefinite"/><animate attributeName="x" values="430;330;430" dur="5s" repeatCount="indefinite"/></rect>"""
    save("footer.svg", svg(900, 120, body, c["quote"]))

# ─────────────────────────── README ───────────────────────────
def readme(c):
    u = c["username"]
    btns = ["btn-github.svg", "btn-linkedin.svg"]
    links = [f"https://github.com/{u}", c["linkedin"]]
    alts = ["GitHub", "LinkedIn"]
    if c["portfolio"]:
        btns.append("btn-portfolio.svg"); links.append(c["portfolio"]); alts.append("Portfolio")
    brow = " ".join(f'<a href="{l}"><img src="assets/{b}" alt="{a}"/></a>' for b, l, a in zip(btns, links, alts))
    proj = " ".join(f'<a href="{p["url"]}"><img src="assets/project-{i}.svg" width="49%" alt="{esc(p["title"])}"/></a>' for i, p in enumerate(c["projects"], 1))
    h = lambda n: f'<img src="assets/header-{n:02d}.svg" alt="section {n}"/>'
    return f"""<p align="center">
  <img src="assets/hero.svg" alt="{c['name']} - {c['role']}"/>
</p>

<p align="center">
  {brow}
</p>

{h(1)}
<p align="center"><img src="assets/identity.svg" alt="About me"/></p>
<p align="center"><img src="assets/terminal.svg" alt="Terminal"/></p>

{h(2)}
<p align="center"><img src="assets/stats.svg" alt="At a glance"/></p>

{h(3)}
<p align="center"><img src="assets/focus.svg" alt="Focus areas"/></p>

{h(4)}
<p align="center"><img src="assets/stack.svg" alt="Tech stack"/></p>

{h(5)}
<p align="center">
  {proj}
</p>

<p align="center"><img src="assets/footer.svg" alt="{esc(c['quote'])}"/></p>
"""

def main():
    c = CONFIG
    os.makedirs("assets", exist_ok=True)
    hero(c)
    button("btn-github.svg", "GitHub", PURPLE)
    button("btn-linkedin.svg", "LinkedIn", CYAN)
    if c["portfolio"]: button("btn-portfolio.svg", "Portfolio", "#fbbf24")
    for i, t in enumerate(["About me", "At a glance", "Focus areas", "Tech stack", "Projects"], 1):
        header(i, t)
    identity(c); terminal(c); stats(c); focus(c); stack(c); projects(c); footer(c)
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme(c))
    print("✓ README.md and assets/ generated")

if __name__ == "__main__":
    main()
