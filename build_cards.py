"""Builds the project cards. Edit PROJECTS, then run from the repo root:  python build_cards.py"""
import os, re, textwrap
from html import escape

USER = "unthinkingFool"

# One entry per project. "type" picks the label, colour and diagram (see TYPES).
PROJECTS = [
    dict(repo="AttentionIsAllYouNeed", type="model", title="Transformer",
         desc="The original architecture in PyTorch, applied to English to Bengali translation.",
         tags="PyTorch · Attention"),
    dict(repo="equation-verifier", type="tool", title="Autograd Explorer",
         desc="Turns an equation into a graph and animates forward and backward passes.",
         tags="TypeScript · React"),
    dict(repo="Corrective-RAG", type="rag", title="Corrective RAG",
         desc="Grades retrieved documents, rewrites weak queries and searches the web.",
         tags="RAG · LLM evaluator"),
    dict(repo="Self-RAG", type="rag", title="Self-RAG",
         desc="Decides when to retrieve, then checks and revises its own answer.",
         tags="RAG · Self-evaluation"),
    dict(repo="Advanced-RAG-Techniques", type="rag", title="Advanced RAG",
         desc="Chunking and indexing strategies for retrieval, including RAPTOR.",
         tags="Chunking · Indexing"),
    dict(repo="OfficeMate", type="agent", title="OfficeMate",
         desc="Enterprise agent designed around permissions and approvals. Early build.",
         tags="Python · Agents"),
    dict(repo="sql-data-warehouse-with-NL2SQL-ai-integration", type="data", title="NL2SQL Warehouse",
         desc="Layered SQL warehouse that you can query in plain English.",
         tags="SQL Server · RAG"),
]

# Diagram shorthand: boxes are "label@column,row" on a 3 x 3 grid; links join box numbers.
def D(boxes, links): return boxes.split(), [tuple(map(int, l.split("-"))) for l in links.split()]

# type: (card label, colour, diagram)
TYPES = {
    "model":       ("MODELS",        "#58a6ff", D("tokens@0,1 attention@1,0 ffn@1,2 output@2,1", "0-1 0-2 1-3 2-3")),
    "ml":          ("MACHINE LEARNING", "#79c0ff", D("data@0,1 train@1,1 eval@2,1 tune@1,2", "0-1 1-2 2-3 3-1")),
    "rag":         ("RETRIEVAL",     "#bc8cff", D("query@0,0 docs@0,2 retrieve@1,1 answer@2,1", "0-2 1-2 2-3")),
    "agent":       ("AI AGENT",      "#3fb950", D("goal@0,1 agent@1,1 tools@2,0 memory@2,2", "0-1 1-2 1-3")),
    "multi_agent": ("MULTI-AGENT",   "#56d364", D("planner@1,0 research@0,2 writer@1,2 critic@2,2", "0-1 0-2 0-3")),
    "ai_platform": ("AI PLATFORM",   "#a5d6ff", D("users@1,0 gateway@1,1 models@0,2 tools@1,2 evals@2,2", "0-1 1-2 1-3 1-4")),
    "fullstack":   ("FULL STACK",    "#f0883e", D("web@0,1 API@1,1 database@2,1 auth@1,0", "0-1 1-2 3-1")),
    "saas_ai":     ("AI SAAS",       "#ffa657", D("web@0,1 API@1,1 LLM@2,0 database@2,2 billing@1,2", "0-1 1-2 1-3 1-4")),
    "backend":     ("BACKEND",       "#d29922", D("client@0,1 API@1,1 cache@2,0 database@2,2", "0-1 1-2 1-3")),
    "frontend":    ("FRONTEND",      "#f778ba", D("state@0,1 view@1,1 mobile@2,0 desktop@2,2", "0-1 1-2 1-3")),
    "mobile":      ("MOBILE",        "#ff9bce", D("app@0,1 API@1,1 push@2,0 sync@2,2", "0-1 1-2 1-3")),
    "data":        ("DATA",          "#39c5cf", D("sources@0,1 bronze@1,0 silver@1,1 gold@1,2 insights@2,1", "0-1 1-2 2-3 3-4")),
    "mlops":       ("MLOPS",         "#e3b341", D("commit@0,0 build@1,0 deploy@2,0 monitor@2,2 retrain@0,2", "0-1 1-2 2-3 3-4 4-1")),
    "tool":        ("DEV TOOL",      "#ff7b72", D("input@0,1 parse@1,1 visual@2,0 report@2,2", "0-1 1-2 1-3")),
    "extension":   ("EXTENSION",     "#ffab70", D("page@0,1 scan@1,1 output@2,1 browser@1,0", "3-1 0-1 1-2")),
    "security":    ("SECURITY",      "#f85149", D("request@0,1 guard@1,1 allow@2,0 block@2,2", "0-1 1-2 1-3")),
    "game":        ("GAME",          "#db61a2", D("input@0,1 update@1,0 render@2,1 state@1,2", "0-1 1-2 2-3 3-1")),
    "research":    ("RESEARCH",      "#d2a8ff", D("paper@0,1 build@1,1 test@2,1 notes@1,2", "0-1 1-2 2-3")),
    "other":       ("PROJECT",       "#8b949e", D("idea@0,1 build@1,1 ship@2,1", "0-1 1-2")),
}

def diagram(spec, colour):
    boxes, links = spec
    items = []
    for box in boxes:
        label, pos = box.split("@")
        col, row = map(int, pos.split(","))
        items.append((label, 52 + col * 88, 30 + row * 38))
    out = "".join(f'<path class="f" d="M{items[a][1]} {items[a][2]}L{items[b][1]} {items[b][2]}" stroke="{colour}" stroke-width="1.6" fill="none"/>' for a, b in links)
    for i, (label, x, y) in enumerate(items):
        out += (f'<rect class="b" style="animation-delay:{i*.4:.1f}s" x="{x-34}" y="{y-12}" width="68" height="24" rx="7" fill="#161b22" stroke="{colour}" stroke-width="1.5"/>'
                f'<text x="{x}" y="{y+4}" font-size="11" text-anchor="middle" fill="#e6edf3">{label}</text>')
    return out

def card(p):
    if p["type"] not in TYPES:
        raise SystemExit(f'{p["title"]}: unknown type "{p["type"]}". Use one of: {", ".join(TYPES)}')
    label, c, spec = TYPES[p["type"]]
    lines = textwrap.wrap(p["desc"], 34)
    if len(lines) > 4 or len(p["title"]) > 22 or len(p["tags"]) > 36:
        raise SystemExit(f'{p["title"]}: shorten the title (22), tags (36) or description (4 lines)')
    body = "".join(f'<text x="22" y="{198+i*20}" font-size="14" fill="#9da7b3">{escape(l)}</text>' for i, l in enumerate(lines))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 310">
<defs><radialGradient id="r"><stop offset="0" stop-color="{c}" stop-opacity=".3"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>
<style>text{{font-family:Segoe UI,Helvetica,Arial,sans-serif}}.f{{stroke-dasharray:5 7;animation:f 1.4s linear infinite}}@keyframes f{{to{{stroke-dashoffset:-24}}}}.b{{animation:b 3s ease-in-out infinite}}@keyframes b{{50%{{stroke-opacity:.35}}}}@media (prefers-reduced-motion:reduce){{.f,.b{{animation:none}}}}</style>
<rect x="1" y="1" width="278" height="308" rx="16" fill="#0d1117" stroke="{c}" stroke-opacity=".45" stroke-width="1.5"/>
<ellipse cx="140" cy="68" rx="130" ry="62" fill="url(#r)"/>{diagram(spec, c)}
<path d="M22 130H258" stroke="#21262d"/>
<text x="22" y="150" font-size="11" font-weight="700" letter-spacing="1.5" fill="{c}">{label}</text>
<text x="22" y="174" font-size="20" font-weight="700" fill="#f0f6fc">{escape(p["title"])}</text>
{body}
<text x="22" y="288" font-size="12" font-weight="600" fill="{c}">{escape(p["tags"])}</text>
</svg>'''
    name = p["repo"].lower()
    with open(f"assets/{name}.svg", "w", encoding="utf-8") as f:
        f.write(svg)
    alt = escape(f'{p["title"]}: {p["desc"]}')
    return f'  <a href="https://github.com/{USER}/{p["repo"]}"><img src="assets/{name}.svg" width="32%" alt="{alt}"></a>'

def main():
    repos = [p["repo"].lower() for p in PROJECTS]
    if len(repos) != len(set(repos)):
        raise SystemExit("The same repo is listed twice.")
    with open("README.md", encoding="utf-8") as f:
        readme = f.read()
    marker = r"<!-- projects:start -->.*?<!-- projects:end -->"
    if not re.search(marker, readme, flags=re.S):
        raise SystemExit("README.md is missing the projects:start / projects:end lines.")
    os.makedirs("assets", exist_ok=True)
    cards = [card(p) for p in PROJECTS]
    rows = ['<p align="center">\n' + "\n".join(cards[i:i+3]) + "\n</p>" for i in range(0, len(cards), 3)]
    block = "<!-- projects:start -->\n" + "\n".join(rows) + "\n<!-- projects:end -->"
    with open("README.md", "w", encoding="utf-8") as f:
        f.write(re.sub(marker, lambda _: block, readme, flags=re.S))
    print(f"Built {len(cards)} cards.")

if __name__ == "__main__":
    main()