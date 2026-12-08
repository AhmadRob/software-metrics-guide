#!/usr/bin/env python3
"""Render source/cheatsheet.html to Software-Metrics-Cheat-Sheet.pdf (needs Node.js + Playwright)."""
import subprocess, pathlib, tempfile, os
SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent / "Software-Metrics-Cheat-Sheet.pdf"
JS = r"""const {chromium}=require('playwright');(async()=>{const [,,s,o]=process.argv;const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+s);await p.evaluate(()=>document.fonts.ready);
await p.pdf({path:o,format:'A4',printBackground:true,preferCSSPageSize:true,displayHeaderFooter:true,headerTemplate:'<div></div>',
footerTemplate:'<div style="width:100%;font:6.5px DejaVu Sans Mono,monospace;color:#6c6c73;padding:0 8mm;display:flex;justify-content:space-between"><span>METRICS.GUIDE · SOFTWARE METRICS CHEAT SHEET</span><span><span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'});await b.close()})();"""
js = pathlib.Path(tempfile.mkdtemp()) / "sheet.js"; js.write_text(JS)
root = subprocess.check_output(["npm", "root", "-g"]).decode().strip()
subprocess.run(["node", str(js), str(SRC / "cheatsheet.html"), str(OUT)], check=True, env={**os.environ, "NODE_PATH": root})
print("cheat sheet:", OUT)
