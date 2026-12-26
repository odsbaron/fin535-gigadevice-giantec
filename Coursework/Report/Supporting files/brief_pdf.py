"""Export the Chinese reading copy using macOS fonts through Chrome."""
from playwright.sync_api import sync_playwright
from docx import Document
from pathlib import Path
from docx.table import Table
from html import escape
here=Path(__file__).resolve().parent
base=here.parent/'Group3_估值与答辩提要'
style="""
@font-face{font-family:"Kaiti SC";src:local("STKaitiSC-Regular");font-weight:400}
@font-face{font-family:"Kaiti SC";src:local("STKaitiSC-Bold");font-weight:700}
@page{size:letter;margin:0}*{box-sizing:border-box}
body{font-family:"Times New Roman","Kaiti SC","STKaiti","KaiTi","楷体",serif;font-size:12.3pt;color:#202020;margin:0;}
section{position:relative;width:8.5in;height:11in;break-after:page;padding:0.83in .88in .7in}
section:last-child{break-after:auto}
header,footer{position:absolute;left:.88in;right:.88in;display:flex;justify-content:space-between;color:#565656;font-size:10pt;letter-spacing:.3pt}
header{top:.46in}footer{bottom:.42in}
h1{font-size:20pt;line-height:1.25;margin:6pt 0 11pt}h2{font-size:14.2pt;line-height:1.35;margin:8pt 0 4pt}
p{font-size:12.4pt;line-height:1.42;margin:0 0 5pt;text-align:justify}
p.note{font-size:11.4pt;line-height:1.5;margin:5pt 0;color:#414141}
div{font-weight:bold;color:#505050;font-size:10.5pt}
table{width:100%;border-collapse:collapse;table-layout:fixed;border-block:1pt solid #343434;margin:7pt 0 6pt}
td{padding:5.2pt 4.5pt;border-bottom:.4pt solid #c4c4c4;font-size:11.7pt;line-height:1.38;text-align:right}
tr:last-child td{border-bottom:1pt solid #343434}
td:first-child,table.t1 td:last-child{text-align:left}
tr:first-child{font-weight:bold;background:#eaeaea}
.t1 tr:nth-child(4),.t2 tr:nth-child(5){font-weight:bold;background:#f3f3f3}
.t1 td:nth-child(1){width:25%}.t1 td:nth-child(2){width:17%}
.t2 td:first-child{width:35%}.t2 td:nth-child(3){width:18%}
"""
doc=Document(base.with_suffix('.docx'))
ht='<html lang="zh-CN"><meta charset="utf-8"><style>'+style+'</style><body>'
pg=0
for item in doc.iter_inner_content():
    if isinstance(item,Table):
        ht+=f'<table class="t{pg}">'
        for row in item.rows:ht+='<tr>'+''.join('<td>'+escape(c.text)+'</td>' for c in row.cells)+'</tr>'
        ht+='</table>'
        continue
    if item.text.startswith('FIN 535'):
        if pg:ht+='</article></section>'
        pg+=1
        ht+=f'<section><header><span>FIN 535　 /　 Group3　　 收购方案答辩提要</span><span>{pg}</span></header><footer><span>小组审阅稿　 /　 假设交易</span><span>估值日　2026 年 12 月 15 日</span></footer><article>'
        ht+='<div>'+escape(item.text.split('/')[-1].strip())+'</div>'
        continue
    tag={'Heading 1':'h1','Heading 2':'h2'}.get(item.style.name,'p')
    flag=' class="note"' if tag=='p' and item.runs[0].font.size.pt<11 else ''
    ht+=f'<{tag}{flag}>'+''.join(('<b>'+escape(r.text)+'</b>' if r.bold else escape(r.text)) for r in item.runs)+f'</{tag}>'
ht+='</article></section></body></html>'
with sync_playwright() as pw:
    browser=pw.chromium.launch(channel='chrome',headless=True)
    page=browser.new_page()
    page.emulate_media(media='print');page.set_content(ht);page.evaluate('document.fonts.ready')
    gaps=page.evaluate('Array.from(document.querySelectorAll("section"),s=>s.querySelector("footer").getBoundingClientRect().top-s.querySelector("article").getBoundingClientRect().bottom)')
    print('Remaining vertical space in CSS pixels',gaps)
    assert min(gaps)>=10,gaps
    page.pdf(path=str(base.with_suffix('.pdf')),print_background=True,prefer_css_page_size=True)
    browser.close()

