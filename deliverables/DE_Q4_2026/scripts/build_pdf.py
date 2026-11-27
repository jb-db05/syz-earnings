import json, re, html, sys, subprocess
sys.path.insert(0, "/home/claude/de")
import content as C
from PIL import Image
W1, W2, W1P, W2P = int(sys.argv[1]) if len(sys.argv) > 1 else 74, int(sys.argv[2]) if len(sys.argv) > 2 else 92, 66, 88
OUT = "/home/claude/de/Earnings_Update_DE_Q42026"
tpl = open("/home/claude/template.html").read()
P = lambda t: f"<p>{t}</p>"
fill = dict(
    DOC_TYPE="Earnings update", DATE=C.DATE, TITLE=C.TITLE,
    QUOTE_BLOCK=f'<div class="quote"><p>&ldquo;{C.QUOTE}&rdquo;</p><div class="who">{C.QUOTE_WHO}</div></div>',
    COMPANY_INTRO=C.COMPANY_INTRO,
    TAKEAWAYS="\n".join(f'<li><span class="tag {t}">{l}</span><span class="t">{x}</span></li>' for t, l, x in C.TAKEAWAYS),
    KPI_TILES="\n".join(f'<td><div class="lbl">{a}</div><div class="val">{b}</div><div class="sub {s}">{c}</div></td>' for a, b, c, s in C.KPIS),
    H_P1=C.H_P1, P1_PARAGRAPH=P(C.P1), C1_TITLE=C.C1_TITLE, C1_SUB=C.C1_SUB, C1_IMG="/home/claude/de/c1_crop.png",
    C1_COMMENT=P(C.C1_COMMENT), BASE_CASE=C.BASE_CASE, UP_HEAD="What would strengthen our view",
    DOWN_HEAD="What would change our view", UPSIDE=C.UPSIDE, DOWNSIDE=C.DOWNSIDE,
    P2_TITLE="Beyond the key takeaways", H_A1=C.H_A1, A1_PARAGRAPHS="".join(P(p) for p in C.A1), H_A2=C.H_A2,
    A2_PARAGRAPHS=P(C.A2), H_C2=C.H_C2, C2_TITLE=C.C2_TITLE, C2_SUB=C.C2_SUB, C2_IMG="/home/claude/de/c2_crop.png",
    C2_COMMENT=P(C.C2_COMMENT), SOURCE_LINE=C.SOURCE_LINE, W1=W1, W2=W2)
h = tpl
for k, v in fill.items():
    h = h.replace("{{" + k + "}}", str(v))
assert "{{" not in h and "—" not in h
open("/home/claude/de/doc.html", "w").write(h)
from weasyprint import HTML; HTML("/home/claude/de/doc.html").write_pdf(OUT + ".pdf")
from pdf2image import convert_from_path
pages = convert_from_path(OUT + ".pdf", dpi=100)
for i, p in enumerate(pages): p.save(f"/home/claude/de/page{i+1}.png")
print("pages:", len(pages))

# ---- fill.json for the PPTX (plain text)
u = lambda s: html.unescape(s).replace("−", "-")
disc = re.findall(r"<p>(This communication has been issued.*?)</p>|<p>((?:This information|This communication is not|This communication may|Past performance|Nothing in|Should a recipient).*?)</p>", tpl, re.S)
disc = [u(a or b) for a, b in disc]
assert len(disc) == 7, len(disc)
asp = lambda p: (lambda im: im.size[1] / im.size[0])(Image.open(p))
fj = dict(LOGO="/home/claude/syz_logo_hq.png", GRADBAR="/home/claude/syz_gradbar.png", DOC_TYPE="Earnings update",
          DATE=C.DATE, TITLE=u(C.TITLE), QUOTE=u(C.QUOTE), QUOTE_WHO=u(C.QUOTE_WHO), COMPANY_INTRO=u(C.COMPANY_INTRO),
          TAKEAWAYS=[dict(tag=t, label=l, text=u(x)) for t, l, x in C.TAKEAWAYS],
          KPIS=[dict(label=u(a), value=u(b), sub=u(c), sign=s) for a, b, c, s in C.KPIS],
          H_P1=u(C.H_P1), P1_PARAGRAPH=u(C.P1), C1_TITLE=u(C.C1_TITLE), C1_SUB=u(C.C1_SUB), C1_IMG=fill["C1_IMG"],
          C1_ASPECT=asp(fill["C1_IMG"]), W1=W1P, C1_COMMENT=u(C.C1_COMMENT), BASE_CASE=u(C.BASE_CASE),
          UPSIDE=u(C.UPSIDE), DOWNSIDE=u(C.DOWNSIDE), P2_TITLE="Beyond the key takeaways", H_A1=u(C.H_A1),
          A1_PARAGRAPHS=[u(p) for p in C.A1], H_A2=u(C.H_A2), A2_PARAGRAPH=u(C.A2), H_C2=u(C.H_C2),
          C2_TITLE=u(C.C2_TITLE), C2_SUB=u(C.C2_SUB), C2_IMG=fill["C2_IMG"], C2_ASPECT=asp(fill["C2_IMG"]), W2=W2P,
          C2_COMMENT=u(C.C2_COMMENT), SOURCE_LINE=u(C.SOURCE_LINE), DISCLAIMER=disc)
json.dump(fj, open("/home/claude/de/fill.json", "w"), ensure_ascii=False, indent=1)
