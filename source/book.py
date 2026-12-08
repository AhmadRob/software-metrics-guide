#!/usr/bin/env python3
"""Make the printable book (PDF) from the same content as the website.
Usage: python3 book.py <site_out_dir>   (needs node + playwright, pypdf, pdftotext)"""
import json, re, sys, html, subprocess, pathlib, tempfile
from config import SITE, PARTS
from build import read_topic, SRC

OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else SRC.parent
TMP = pathlib.Path(tempfile.mkdtemp())
CSS = (SRC / "assets" / "site.css").read_text(encoding="utf-8")

BOOK_CSS = """
:root{--f:'Inter',sans-serif;--m:'DejaVu Sans Mono',monospace;--fm:'Latin Modern Math','DejaVu Math TeX Gyre',serif;--bg:#fff;--card:#fbfaf8;--paper:#f3f1ec}
@page{size:A4;margin:18mm 17mm 20mm}
html,body{background:#fff;overflow:visible!important}
.flow{margin-left:13px}
.part-open .num{left:0!important}
.stair{overflow:visible}.stair>div{min-width:0!important;flex:1 1 0!important}
.formula{overflow:visible}
body{font:9.6pt/1.5 var(--f);color:#111214}
.ruler,.top,.side,.toc{display:none}
h1,h2,h3,.f-card .name,.det .dn{font-family:'Inter Display','Inter',sans-serif;font-stretch:normal}
h2{font-size:15pt}h3{font-size:11.5pt;margin:18px 0 8px}h4{font-size:10.2pt;margin:14px 0 6px}
p,li{orphans:3;widows:3}
section.blk{padding:16px 0 2px;margin-top:10px;border-top:1px solid var(--hair)}
section.blk .sh{margin-bottom:10px}
.f-card,.det,.tbl-wrap,figure,.smell,.trap,.mist>div,.q,.flow>div,pre,.rule,.gqm,.iso>div,.stair>div{break-inside:avoid}
h2,h3,h4,.sh{break-after:avoid}
.tbl-wrap{overflow:visible}
table{font-size:8.6pt}
th,td{padding:6px 9px}
.formula math{font-size:1.15em}
figure svg{max-width:360px}
figure svg.wide{max-width:100%}
.fig-scroll svg.wide{min-width:0}
.two{grid-template-columns:1fr 1fr!important;gap:4px 18px}
.ba{grid-template-columns:1fr 1fr!important}
pre{font-size:7.6pt;line-height:1.55;white-space:pre-wrap}
.q{padding:10px 0}
.q .ans{margin-top:6px;padding:10px 12px}
.q .ans::before{content:"Answer";display:block;font:600 7pt var(--m);letter-spacing:.08em;color:var(--red);margin-bottom:4px}
.view{font-size:9pt}
.why li{padding:6px 0}
.chapter{break-before:page}
.chap-head{padding:0 0 10px;border-bottom:2px solid #111214;margin-bottom:6px;position:relative}
.chap-head .kicker{font:500 7.5pt var(--m);color:var(--red);letter-spacing:.08em}
.chap-head h1{font-size:25pt;margin:6px 0 8px;line-height:1.05;letter-spacing:-.03em}
.chap-head .lede{font-size:11pt;max-width:none;color:#3b3b41}
.chap-head .src{font:500 7.5pt var(--m);color:#6c6c73;margin-top:8px}
.part-open{break-before:page;height:245mm;display:flex;flex-direction:column;justify-content:flex-end;padding-bottom:20mm;position:relative}
.part-open .num{position:absolute;top:0;left:-4mm;font:800 210pt/1 'Inter Display';color:transparent;-webkit-text-stroke:1.2px #c0102b;letter-spacing:-.06em}
.part-open .kicker{font:500 9pt var(--m);color:var(--red);letter-spacing:.1em}
.part-open h1{font-size:38pt;line-height:1;margin:8px 0 12px;letter-spacing:-.04em}
.part-open p{font-size:12pt;color:#3b3b41;max-width:60ch}
.part-open ol{margin:16px 0 0;padding:0;list-style:none;border-top:1px solid #111214}
.part-open li{display:flex;gap:12px;padding:7px 0;border-bottom:1px solid var(--hair);font-size:11pt}
.part-open li span{font:500 8pt var(--m);color:#6c6c73;padding-top:3px}
.qz-print ol{padding-left:18px}.qz-print li{margin:6px 0}
.qz-print .op{display:block;margin-left:2px;color:#3b3b41}
.key{font-size:8.8pt;color:#3b3b41;border-top:1px dashed var(--hair2);padding-top:8px;margin-top:10px}
.key b{color:var(--red)}
.toc-page h1{font-size:30pt;letter-spacing:-.03em;margin:0 0 16px}
.toc-part{margin:10px 0 2px;font:600 8pt var(--m);color:var(--red);letter-spacing:.08em}
.toc-row{display:flex;align-items:baseline;gap:8px;font-size:9.6pt;padding:1.5px 0}
.toc-row .t{flex:none}.toc-row .dots{flex:1;border-bottom:1px dotted #9a989f;transform:translateY(-3px)}.toc-row .p{font:500 9pt var(--m)}
.gl-print .ent{display:grid;grid-template-columns:42mm 1fr;gap:10px;padding:5px 0;border-bottom:1px solid var(--hair);font-size:8.8pt;break-inside:avoid}
.gl-print dt{font-weight:700}.gl-print dt small{display:block;font:500 7pt var(--m);color:#6c6c73;font-weight:400}
.gl-print dd{margin:0;color:#3b3b41}
.gl-print h3{font:600 9pt var(--m);color:var(--red);margin:14px 0 2px}
.front{break-after:page}
.howto .flow>div{font-size:10pt}
"""

COVER = """<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@page{size:A4;margin:0}html,body{margin:0;height:100%}
body{font-family:'Inter',sans-serif;color:#111214;background:#f7f6f3;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.c{position:relative;width:210mm;height:297mm;overflow:hidden;box-sizing:border-box;padding:22mm 20mm}
.grid{position:absolute;inset:0;background:radial-gradient(circle,rgba(17,18,20,.13) .6px,transparent .9px) 0 0/5mm 5mm}
.ruler{position:absolute;left:20mm;right:20mm;top:120mm;height:16mm;
 background:repeating-linear-gradient(90deg,#111214 0 .3mm,transparent .3mm 2mm) bottom/100% 3mm no-repeat,repeating-linear-gradient(90deg,#111214 0 .3mm,transparent .3mm 10mm) bottom/100% 7mm no-repeat;border-bottom:.4mm solid #111214}
.ruler i{position:absolute;left:58%;bottom:-4mm;width:1.2mm;height:24mm;background:#c0102b}
.reads{position:absolute;left:20mm;right:20mm;top:96mm;height:24mm;font:500 9pt 'DejaVu Sans Mono',monospace}
.reads span{position:absolute;bottom:0;padding-left:2mm;border-left:.3mm dashed #c0102b;padding-bottom:1mm}
.brand{position:relative;font:800 13pt 'Inter Display';letter-spacing:-.02em}.brand em{font-style:normal;color:#c0102b}
.kick{position:relative;margin-top:150mm;font:500 9pt 'DejaVu Sans Mono',monospace;color:#c0102b;letter-spacing:.14em}
h1{position:relative;font:800 46pt/0.98 'Inter Display';letter-spacing:-.045em;margin:5mm 0 6mm;max-width:150mm}
.sub{position:relative;font-size:13pt;color:#3b3b41;max-width:130mm;line-height:1.45}
.foot{position:absolute;left:20mm;right:20mm;bottom:20mm;display:flex;justify-content:space-between;align-items:flex-end;font-size:9pt;color:#3b3b41;border-top:.3mm solid #111214;padding-top:4mm}
.foot b{color:#111214}
.p2{padding:30mm 24mm;font-size:10pt;line-height:1.6;color:#3b3b41;background:#fff}
.p2 h2{font:700 13pt 'Inter Display';color:#111214;margin:0 0 4mm}
.p2 .bottom{position:absolute;left:24mm;right:24mm;bottom:24mm;font-size:8.5pt}
</style></head><body>
<div class="c"><div class="grid"></div>
<div class="brand">{brand}</div>
<div class="reads"><span style="left:6%">V(g) = 5</span><span style="left:30%;bottom:8mm">LCOM2 = 4</span><span style="left:52%;bottom:3mm">I = 1/4</span><span style="left:74%;bottom:10mm">FP = 59</span></div>
<div class="ruler"><i></i></div>
<div class="kick">STUDY NOTES</div>
<h1>{title}</h1>
<div class="sub">Formulas, worked examples, common mistakes and practice with answers, one chapter per topic.</div>
<div class="foot"><div><b>{author}</b><br>{year}</div><div style="text-align:right;max-width:110mm">Based on <b>{course}</b><br>taught by {instructor}, KFUPM</div></div>
</div>
<div class="c p2"><h2>{title}</h2><p>{credit}</p>
<p>This book is the printable edition of the website <b>Metrics.guide</b>. Interactive tools from the website are left out; every fact, formula, example, practice problem and answer is kept.</p>
<div class="bottom">© {year} {author}. Free to read, print and share for study.</div></div>
</body></html>"""

def quiz_print(h):
    def rep(m):
        data = json.loads(html.unescape(m.group(1)))
        qs = "".join(f'<li>{q["q"]}' + "".join(f'<span class="op">{"ABC"[j]}. {o}</span>' for j, o in enumerate(q["o"])) + "</li>" for q in data)
        key = " · ".join(f'<b>{i+1} {"ABC"[q["a"]]}</b> {q["w"]}' for i, q in enumerate(data))
        return f'<div class="qz-print"><ol>{qs}</ol><p class="key">Answers: {key}</p></div>'
    return re.sub(r"""<div class="quiz" data-quiz='(.*?)'></div>""", rep, h, flags=re.S)

def chapter_html(slug, title, pnum, pname, k):
    meta, secs = read_topic("en", slug)
    out = [f'<div class="chapter" id="ch-{slug}"><div class="chap-head"><div class="kicker">PART {pnum} · CHAPTER {k}</div><h1>{title}</h1><p class="lede">{meta.get("lede","")}</p>'
           + (f'<div class="src">{meta["source"]}</div>' if meta.get("source") else "") + "</div>"]
    n = 0
    for s in secs:
        if "no-print" in s.get("class", ""): continue
        b = s["body"]
        b = re.sub(r'<div class="lab[^"]*" data-widget="[^"]*"></div>', "", b)
        b = re.sub(r'<p class="mono">(Pick|Change|Add|Type|Tap)[^<]*</p>', "", b)
        b = quiz_print(b)
        b = re.sub(r"<p>Check with the calculator[^<]*</p>", "", b)
        b = b.replace("<details>", "<div>").replace("</details>", "</div>")
        b = re.sub(r"<summary>.*?</summary>", "", b, flags=re.S)
        n += 1
        out.append(f'<section class="blk"><div class="sh"><span class="mono">{n:02d}</span><h2>{s.get("data-title","")}</h2></div>{b}</section>')
    out.append("</div>")
    return "".join(out)

def body_html(pages):
    S = []
    # contents
    S.append('<div class="front toc-page"><h1>Contents</h1>')
    k = 0
    S.append(f'<div class="toc-row"><span class="t">How to use this book</span><span class="dots"></span><span class="p">{pages.get("howto","")}</span></div>')
    for num, name, desc, _, topics in PARTS:
        S.append(f'<div class="toc-part">PART {num} · {name.upper()}</div>')
        for slug, t in topics:
            k += 1
            S.append(f'<div class="toc-row"><span class="t">{k}. {t}</span><span class="dots"></span><span class="p">{pages.get(slug,"")}</span></div>')
    S.append('<div class="toc-part">APPENDICES</div>')
    for a, t in (("formulas", "A. Every formula on one page"), ("glossary", "B. Glossary")):
        S.append(f'<div class="toc-row"><span class="t">{t}</span><span class="dots"></span><span class="p">{pages.get(a,"")}</span></div>')
    S.append("</div>")
    # how to use
    S.append('<div class="chapter howto" id="ch-howto"><div class="chap-head"><div class="kicker">BEFORE YOU START</div><h1>How to use this book</h1>'
             '<p class="lede">Twenty-five short chapters in five parts. Read the parts in order the first time; later, jump straight to a chapter.</p></div>'
             '<section class="blk"><div class="sh"><h2>Every chapter has the same shape</h2></div><div class="flow">'
             '<div><b>One sentence</b> under the title says what the topic is.</div><div><b>Why it matters</b> gives the reason to care.</div>'
             '<div><b>The rule</b>: the formula or definition, with every symbol explained.</div><div><b>Worked examples</b>, step by step.</div>'
             '<div><b>Common mistakes</b> collects the traps in one place.</div><div><b>Practice</b> problems with full answers, then a short <b>Check yourself</b> quiz with an answer key.</div></div>'
             '<p>For a quick revision, read only “The rule”, the examples and “Common mistakes” in each chapter, then try the practice. Appendix A lists every formula; Appendix B explains every term and abbreviation.</p></section></div>')
    k = 0
    for num, name, desc, _, topics in PARTS:
        S.append(f'<div class="part-open" id="part-{num}"><div class="num">{num}</div><div class="kicker">PART {num}</div><h1>{name}</h1><p>{desc}</p><ol>')
        kk = k
        for slug, t in topics:
            kk += 1; S.append(f"<li><span>{kk:02d}</span>{t}</li>")
        S.append("</ol></div>")
        for slug, t in topics:
            k += 1
            S.append(chapter_html(slug, t, num, name, k))
    # appendix A: formulas
    f = (SRC / "content" / "en" / "_formulas.html").read_text(encoding="utf-8")
    tables = re.findall(r'<section data-title="([^"]+)">(.*?)</section>', f, re.S)[:2]
    S.append('<div class="chapter" id="ch-formulas"><div class="chap-head"><div class="kicker">APPENDIX A</div><h1>Every formula on one page</h1>'
             '<p class="lede"><b>m</b> = methods, <b>a</b> = attributes (instance variables), <b>p(Aᵢ)</b> = number of methods that use attribute Aᵢ.</p></div>')
    for t, b in tables: S.append(f'<section class="blk"><div class="sh"><h2>{t}</h2></div>{b}</section>')
    S.append("</div>")
    # appendix B: glossary
    gl = json.loads((SRC / "data" / "en" / "glossary.json").read_text(encoding="utf-8"))
    S.append('<div class="chapter gl-print" id="ch-glossary"><div class="chap-head"><div class="kicker">APPENDIX B</div><h1>Glossary</h1><p class="lede">Every term and abbreviation in the book, in plain words.</p></div><dl>')
    letter = ""
    for g in sorted(gl, key=lambda g: g["term"].lower()):
        L = g["term"][0].upper()
        if L != letter: letter = L; S.append(f"<h3>{L}</h3>")
        full = f'<small>{html.escape(g["full"])}</small>' if g.get("full") else ""
        S.append(f'<div class="ent"><dt>{html.escape(g["term"])}{full}</dt><dd>{html.escape(g["def"])}</dd></div>')
    S.append("</dl></div>")
    defs = re.search(r'<svg width="0" height="0".*?</svg>', (OUT / "index.html").read_text(encoding="utf-8"), re.S).group(0)
    fit = "<script>document.fonts.ready.then(()=>{document.querySelectorAll('.formula').forEach(f=>{const m=f.querySelector('math');if(!m)return;let fs=parseFloat(getComputedStyle(m).fontSize),n=0;const W=()=>Math.max(m.scrollWidth,...[...m.children].map(c=>c.getBoundingClientRect().width));while(W()>f.clientWidth-16&&n<30){fs*=.94;m.style.fontSize=fs+'px';n++}})})</script>"
    return f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><style>{CSS}{BOOK_CSS}</style></head><body>{defs}<main><div class="col" style="max-width:none">{"".join(S)}</div></main>{fit}</body></html>'

PDFJS = r"""
const {chromium}=require('playwright');
(async()=>{const [,,src,out,foot]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:665,height:1000}});
await p.emulateMedia({media:'print'});await p.goto('file://'+src,{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
await p.pdf({path:out,format:'A4',printBackground:true,preferCSSPageSize:true,displayHeaderFooter:foot==='1',
 headerTemplate:'<div></div>',
 footerTemplate:'<div style="width:100%;font:7px DejaVu Sans Mono,monospace;color:#6c6c73;padding:0 17mm;display:flex;justify-content:space-between"><span>AN INTRODUCTION TO SOFTWARE METRICS</span><span><span class="pageNumber"></span></span></div>'});
await b.close()})();
"""

def render(src, out, foot):
    js = TMP / "pdf.js"; js.write_text(PDFJS)
    subprocess.run(["node", str(js), str(src), str(out), "1" if foot else "0"], check=True,
                   env={**__import__("os").environ, "NODE_PATH": subprocess.check_output(["npm", "root", "-g"]).decode().strip()})

def find_pages(pdf):
    import pypdf
    r = pypdf.PdfReader(str(pdf)); pages = {}
    order = ["howto"] + [s for p in PARTS for s, _ in p[4]] + ["formulas", "glossary"]
    titles = {"howto": "How to use this book", "formulas": "Every formula on one page", "glossary": "Glossary"}
    k = 0
    for p in PARTS:
        for s, t in p[4]: k += 1; titles[s] = (f"CHAPTER {k}", t)
    for i, pg in enumerate(r.pages):
        txt = pg.extract_text() or ""
        for key in order:
            if key in pages: continue
            t = titles[key]
            if isinstance(t, tuple):
                if re.search(rf"PART \d · {t[0]}\b", txt): pages[key] = i + 1
            elif key == "howto" and "BEFORE YOU START" in txt: pages[key] = i + 1
            elif key == "formulas" and "APPENDIX A" in txt: pages[key] = i + 1
            elif key == "glossary" and "APPENDIX B" in txt: pages[key] = i + 1
    return pages

if __name__ == "__main__":
    import pypdf
    cover = TMP / "cover.html"
    cover.write_text(COVER.replace("{brand}", SITE["brand"]).replace("{title}", SITE["book_title"]).replace("{author}", SITE["author"])
                     .replace("{year}", SITE["year"]).replace("{course}", SITE["course"]).replace("{instructor}", SITE["instructor"])
                     .replace("{credit}", "This book is based on the course <b>{course}</b> taught by <b>{instructor}</b> at {university}. Prepared by {author}.".format(**SITE)), encoding="utf-8")
    render(cover, TMP / "cover.pdf", False)
    body = TMP / "body.html"
    body.write_text(body_html({}), encoding="utf-8"); render(body, TMP / "body1.pdf", True)
    pages = find_pages(TMP / "body1.pdf")
    body.write_text(body_html(pages), encoding="utf-8"); render(body, TMP / "body.pdf", True)
    pages2 = find_pages(TMP / "body.pdf")
    if pages2 != pages: print("page numbers shifted", pages, pages2)
    w = pypdf.PdfWriter()
    for f in ("cover.pdf", "body.pdf"):
        for pg in pypdf.PdfReader(str(TMP / f)).pages: w.add_page(pg)
    w.add_metadata({"/Title": SITE["book_title"], "/Author": SITE["author"], "/Subject": "Software metrics study notes"})
    out = OUT / SITE["book_file"]; w.write(str(out))
    print("book:", out, len(w.pages), "pages", TMP)
