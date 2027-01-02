"""Add a project to PROJECTS, then run:  python build_cards.py  (from the repo root)."""
import re, textwrap
from html import escape

# (file name, repo, category, title, description, tags, diagram, colour)
# diagram: attention | graph | pipeline | loop | gate | layers
PROJECTS = [
 ("transformer","AttentionIsAllYouNeed","MODELS","Transformer","The original architecture in PyTorch, applied to English to Bengali translation.","PyTorch · Attention","attention","#58a6ff"),
 ("autograd","equation-verifier","MODELS","Autograd Explorer","Turns an equation into a graph and animates forward and backward passes.","TypeScript · React","graph","#f0883e"),
 ("crag","Corrective-RAG","RETRIEVAL","Corrective RAG","Grades retrieved documents, rewrites weak queries and searches the web.","RAG · LLM evaluator","pipeline","#bc8cff"),
 ("selfrag","Self-RAG","RETRIEVAL","Self-RAG","Decides when to retrieve, then checks and revises its own answer.","RAG · Self-evaluation","loop","#f778ba"),
 ("advanced-rag","Advanced-RAG-Techniques","RETRIEVAL","Advanced RAG","Chunking and indexing strategies for retrieval, including RAPTOR.","Chunking · Indexing","layers","#39c5cf"),
 ("officemate","OfficeMate","AGENTS","OfficeMate","Enterprise agent designed around permissions and approvals. Early build.","Python · Agents","gate","#3fb950"),
]

def node(x,y,d=0): return f'<circle class="b" style="animation-delay:{d}s" cx="{x}" cy="{y}" r="9" fill="#161b22" stroke="C" stroke-width="2"/>'
def edge(a,b): return f'<path class="f" d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="C" stroke-width="1.8" fill="none"/>'
def draw(points,links):
    return "".join(edge(points[i],points[j]) for i,j in links)+"".join(node(x,y,n*.3) for n,(x,y) in enumerate(points))
DIAGRAMS = {
 "attention": draw([(80,35),(80,65),(80,95),(200,35),(200,65),(200,95)],[(0,3),(0,4),(1,4),(1,5),(2,5),(2,3)]),
 "graph":     draw([(75,40),(75,90),(140,65),(205,65)],[(0,2),(1,2),(2,3)]),
 "pipeline":  draw([(60,45),(140,45),(220,45),(140,95),(220,95)],[(0,1),(1,2),(1,3),(3,4),(4,2)]),
 "loop":      draw([(95,35),(185,35),(185,95),(95,95)],[(0,1),(1,2),(2,3),(3,0)]),
 "layers":    draw([(140,30),(100,65),(180,65),(75,100),(125,100),(155,100),(205,100)],[(3,1),(4,1),(5,2),(6,2),(1,0),(2,0)]),
 "gate":      draw([(65,65),(140,65),(215,35),(215,95)],[(0,1),(1,2),(1,3)]),
}

def card(slug,repo,cat,title,desc,tags,art,c):
    lines = textwrap.wrap(desc,34)
    if len(lines)>4: raise SystemExit(f"{title}: shorten the description")
    body = "".join(f'<text x="22" y="{198+i*20}" font-size="14" fill="#9da7b3">{escape(l)}</text>' for i,l in enumerate(lines))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 310">
<defs><radialGradient id="r"><stop offset="0" stop-color="{c}" stop-opacity=".3"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient></defs>
<style>text{{font-family:Segoe UI,Helvetica,Arial,sans-serif}}.f{{stroke-dasharray:5 7;animation:f 1.4s linear infinite}}@keyframes f{{to{{stroke-dashoffset:-24}}}}.b{{animation:b 3s ease-in-out infinite}}@keyframes b{{50%{{fill:{c}}}}}@media (prefers-reduced-motion:reduce){{.f,.b{{animation:none}}}}</style>
<rect x="1" y="1" width="278" height="308" rx="16" fill="#0d1117" stroke="{c}" stroke-opacity=".45" stroke-width="1.5"/>
<ellipse cx="140" cy="65" rx="130" ry="64" fill="url(#r)"/>{DIAGRAMS[art].replace('"C"',f'"{c}"')}
<path d="M22 126H258" stroke="#21262d"/>
<text x="22" y="148" font-size="11" font-weight="700" letter-spacing="1.5" fill="{c}">{cat}</text>
<text x="22" y="174" font-size="20" font-weight="700" fill="#f0f6fc">{escape(title)}</text>
{body}
<text x="22" y="288" font-size="12" font-weight="600" fill="{c}">{escape(tags)}</text>
</svg>'''
    open(f"assets/{slug}.svg","w",encoding="utf-8").write(svg)
    return f'  <a href="https://github.com/unthinkingFool/{repo}"><img src="assets/{slug}.svg" width="32%" alt="{escape(title)}: {escape(desc)}"></a>'

cards = [card(*p) for p in PROJECTS]
rows = ['<p align="center">\n'+"\n".join(cards[i:i+3])+'\n</p>' for i in range(0,len(cards),3)]
block = "<!-- projects:start -->\n"+"\n".join(rows)+"\n<!-- projects:end -->"
readme = open("README.md",encoding="utf-8").read()
readme = re.sub(r"<!-- projects:start -->.*?<!-- projects:end -->",lambda _:block,readme,flags=re.S)
open("README.md","w",encoding="utf-8").write(readme)
