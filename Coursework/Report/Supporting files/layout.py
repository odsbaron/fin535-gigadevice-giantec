"""Report typesetting. Run with uv run --no-project --with python-docx --with pillow --with pymupdf python report.py"""
from analysis import *
from docx import Document
from docx.shared import Pt,Inches,RGBColor
from docx.oxml import OxmlElement as O
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH as Align,WD_TAB_ALIGNMENT
from docx.enum.table import WD_TABLE_ALIGNMENT,WD_CELL_VERTICAL_ALIGNMENT
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from PIL import Image,ImageDraw,ImageFont
import re,subprocess,io,os
out=here.parent
stem='FIN535_Group3_GigaDevice_Giantec_Final_Report'
def xml(t,**attrs):
    el=O('w:'+t)
    for k,v in attrs.items():el.set(qn('w:'+k),str(v))
    return el
def font(f,s,bold=False,italic=False,color='171717'):
    f.font.name='Times New Roman'
    f.font.size=Pt(s);f.font.bold=bold;f.font.italic=italic
    f.font.color.rgb=RGBColor.from_string(color)
    ft=f._element.get_or_add_rPr().rFonts
    for a in ('asciiTheme','hAnsiTheme','eastAsiaTheme','cstheme'):ft.attrib.pop(qn('w:'+a),None)
    ft.set(qn('w:eastAsia'),'Kaiti SC')
    return f
def init(cn=False):
    global doc,zh,pg,pgs
    pg=0; pgs=[];zh=cn
    doc=Document()
    core=doc.core_properties;core.author='Group3';core.last_modified_by='Group3'
    core.title=('兆易创新拟收购聚辰股份｜估值与答辩提要' if cn else 'GigaDevice’s Proposed Acquisition of Giantec')
    core.subject='FIN 535 • Mergers and Acquisitions • Topic 2';core.comments=''
    for st in doc.styles:
        if st.type in (1,2):font(st,12,st.name.startswith('Heading'))
    sec=doc.sections[0];sec.page_width=Inches(8.5);sec.page_height=Inches(11)
    sec.left_margin=sec.right_margin=Inches(1)
    sec.top_margin=Inches(.95);sec.bottom_margin=Inches(.88)
    sec.header_distance=Inches(.49);sec.footer_distance=Inches(.43)
    sec.different_first_page_header_footer=not cn
    for b in [sec.header,sec.first_page_header]:
        hd=b.paragraphs[0];hd.style="Normal";fmt(hd,12,0,0)
        hd.paragraph_format.tab_stops.add_tab_stop(Inches(6.49),WD_TAB_ALIGNMENT.RIGHT)
        if b is not None and b._element is sec.header._element:font(hd.add_run('FIN 535     /     Group3      •      '+('收购方案答辩提要' if cn else 'GigaDevice and Giantec')),10,color='555555')
        font(hd.add_run('\t'),10)
        hd._p.append(xml('fldSimple',instr='PAGE'))
    ft=sec.footer.paragraphs[0];ft.style="Normal";fmt(ft,12,0,0)
    ft.paragraph_format.tab_stops.add_tab_stop(Inches(6.49),WD_TAB_ALIGNMENT.RIGHT)
    font(ft.add_run(('小组审阅稿     /     假设交易\t估值日    2026 年 12 月 15 日' if cn else 'Group review draft     /     Hypothetical transaction\tValuation date     15 December 2026')),9.5,color='555555')
def fmt(p,line,pre=0,post=0,align=Align.LEFT):
    q=p.paragraph_format;q.alignment=align;q.line_spacing=Pt(line);q.space_before=Pt(pre);q.space_after=Pt(post)
    q.keep_with_next=False;q.keep_together=False;q.widow_control=False
    q.first_line_indent=Pt(0)
    return p
def para(txt='',size=12,line=None,pre=0,post=7,bold=False,it=False,center=False,color='191919',style=None):
    p=fmt(doc.add_paragraph(style=style),line or (21 if zh else 16.5),pre,post,Align.CENTER if center else Align.LEFT)
    for n,s in enumerate(txt.split('**')):
        if s:font(p.add_run(s),size,bold or n%2==1,it,color)
    return p
def head(part,title):
    global pg
    pg+=1;pgs.append(title)
    ph=para(part,10.5,15,post=5,bold=True,color='505050')
    if pg>1:ph.paragraph_format.page_break_before=True
    para(title,18 if not zh else 19,25,post=11,style='Heading 1',bold=True)
def sub(title):return para(title,13,19 if not zh else 21,pre=4,post=3,bold=True,style='Heading 2')
def note(txt):return para(txt,10.5,14 if not zh else 17,pre=3,post=6,color='404040')
def label(title):return para(title,11.5,16 if not zh else 19,pre=4,post=4,bold=True)
def eq(s):return para(s,12,17,pre=1,post=5,center=True,it=True)
def tab(widths,rows,left=(0,),size=11,hi=(),line=None,pad=2.7):
    if isinstance(rows,str):rows=[x.split('|') for x in rows.strip().splitlines()]
    t=doc.add_table(rows=len(rows),cols=len(widths))
    t.alignment=WD_TABLE_ALIGNMENT.CENTER;t.autofit=False
    pr=t._tbl.tblPr
    marg=xml('tblCellMar')
    for a,v in [('top',pad),('bottom',pad),('left',4),('right',4)]:marg.append(xml(a,w=int(v*20),type='dxa'))
    pr.append(marg)
    bd=xml('tblBorders')
    for a in ['top','bottom','insideH','insideV','left','right']:
        enable=a in ['top','bottom','insideH']
        bd.append(xml(a,val='single' if enable else 'nil',sz=7 if a!='insideH' else 3,color='333333' if a!='insideH' else 'D4D4D4'))
    pr.append(bd)
    widths=[Inches(x*6.47/sum(widths)) for x in widths]
    for col,v in zip(t.columns,widths):col.width=v
    for i,row in enumerate(t.rows):
        assert len(widths)==len(rows[i]),rows[i]
        tp=row._tr.get_or_add_trPr();tp.append(xml('cantSplit'))
        if i==0:tp.append(xml('tblHeader'))
        for j,cell in enumerate(row.cells):
            cell.width=widths[j]
            cell.vertical_alignment=WD_CELL_VERTICAL_ALIGNMENT.CENTER
            if i==0 or i in hi:cell._tc.get_or_add_tcPr().append(xml('shd',fill='E9E9E9' if i==0 else 'F4F4F4'))
            p=fmt(cell.paragraphs[0],line or (16.5 if zh else 14),align=Align.LEFT if j in left else Align.RIGHT)
            font(p.add_run(str(rows[i][j])),size,i==0 or i in hi)
    return t
def link(p,title,url,s=11):
    rel=p.part.relate_to(url,RT.HYPERLINK,is_external=True)
    h=O('w:hyperlink');h.set(qn('r:id'),rel)
    run=font(p.add_run(title),s);run.underline=True
    h.append(run._r);p._p.append(h)
def source(idx,issuer,links,post=7):
    p=fmt(doc.add_paragraph(),14.5,post=post);p.paragraph_format.left_indent=Pt(30);p.paragraph_format.first_line_indent=Pt(-30);p.paragraph_format.tab_stops.add_tab_stop(Pt(30))
    font(p.add_run(f'[{idx}]\t{issuer}  '),11,True)
    for j,(s,url) in enumerate(links):
        if j:font(p.add_run('   /   '),10,color='505050')
        if url:link(p,s,url)
        else:font(p.add_run(s),11)
def end():
    name='Group3_估值与答辩提要' if zh else stem
    doc.save(out/(name+'.docx'))
    (here/(name+'.headings.txt')).write_text('\n'.join(pgs))
    print(pg,name)
def cover():
    global pg
    pg+=1;pgs.append('GigaDevice’s Proposed Acquisition of Giantec')
    para('FIN 535     /     MERGERS AND ACQUISITIONS',11,16,pre=66,post=24,center=True,bold=True)
    para('GigaDevice’s Proposed Acquisition of Giantec',21,29,post=11,bold=True,center=True)
    para('Can faster DDR5 qualification justify a 20% premium?',15,23,center=True,it=True,post=43)
    for v in ('**Group3**','HSBC Business School, Peking University','Professor Seungjoon Oh','Final Project Report   ·   Topic 2','Revised December 26, 2026'):
        para(v,12,20,center=True,post=5)
    para('Valuation as of December 15, 2026',11.5,17,pre=44,post=7,center=True)
    para('Hypothetical transaction   /   AI-assisted draft for group review',10.5,15,center=True,color='555555')
def chart(what):
    paths=subprocess.check_output(['swift','-e','import AppKit; for n in ["TimesNewRomanPSMT","TimesNewRomanPS-BoldMT"] {print((CTFontCopyAttribute(NSFont(name:n,size:12)!, kCTFontURLAttribute) as! URL).path)}'],text=True).strip().splitlines()
    sca=5
    h=154 if what=='price' else 169
    im=Image.new('RGB',(468*sca,h*sca),'white');d=ImageDraw.Draw(im)
    def xy(x,y):return (round(x*sca),round(y*sca))
    def line(co,w=.7,col='#222222'):
        d.line([xy(x,y) for x,y in co],width=round(w*sca),fill=col,joint='curve')
    def mark(x,y):
        d.ellipse([xy(x-2.6,y-2.6),xy(x+2.6,y+2.6)],fill='#111111')
    def txt(x,y,s,b=False,an='lm',size=10.5):
        f=ImageFont.truetype(paths[int(b)],round(sca*size));d.text(xy(x,y),s,fill='#191919',font=f,anchor=an)
    if what=='price':
        xx=lambda i: 29+i/119*369
        yy=lambda v: 132-(v-60)*.746
        for val in (60,100,140,180,220):
            y=yy(val);line([(29,y),(398,y)],.45,'#cecece');txt(23,y,str(val),an='rm',size=10)
        for j in range(29,397,7):line([(j,yy(Q)),(j+4,yy(Q))],.9)
        path=[(xx(i),yy(float(row['聚辰收盘']))) for i,row in enumerate(hist[-120:])]
        line(path,1.55)
        mark(*path[-1]);txt(405,yy(Q)-2,'97.20 offer',True);txt(405,yy(F)+2,'81.00 close',True)
        for i,s in zip((0,20,40,60,80,100,119),('Jun 23','Jul 21','Aug 18','Sep 15','Oct 21','Nov 18','Dec 15')):
            txt(xx(i),144,s,an='mm',size=10)
    else:
        xx=lambda t:32+(t-.36)/.28*401
        yy=lambda v:145-(v-4)*11.1
        for v in [4,6,8,10,12,14,16]:
            y=yy(v);line([(32,y),(433,y)],.4,'#C9C9C9');txt(25,y,str(v),an='rm',size=10)
        for m in [.36,.40,.44,.48,.52,.56,.60,.64]:
            txt(xx(m),158,f'{m:.0%}',an='mm',size=10.5)
        for m in [best,ceiling(6)]:
            for j in range(13,142,6):line([(xx(m),j),(xx(m),j+3)],.6,'#777777')
        line([(xx(.36),yy(floors(.36)[0]/1000)),(xx(.64),yy(floors(.64)[0]/1000))],1,'#878787')
        path=[(xx(v),yy(max(floors(v))/1000)) for v in points if .36<=v<=.64 and max(floors(v))<16000]
        line(path,1.7)
        for m in (best,ceiling(6)):mark(xx(m),yy(max(floors(m))/1000))
        txt(xx(.40)+3,yy(12.57),f'{ceiling(6):.4%} cash limit with a six-month reserve',True)
        txt(xx(.48)+5,yy(7.75),'Minimum at 48.0% cash',True)
        txt(xx(.48)+5,yy(9.1),'Both sides break even at RMB 5.69bn',False)
    buf=io.BytesIO();im.save(buf,format='PNG',dpi=(360,360));buf.seek(0)
    p=fmt(doc.add_paragraph(),h+4,post=2,align=Align.CENTER)
    p.paragraph_format.line_spacing=1.0;sh=p.add_run().add_picture(buf,width=Inches(6.45))
    sh._inline.docPr.set('descr','Giantec daily closes and proposed price' if what=='price' else 'Minimum net synergy by cash share at the assumed RMB 81 seller floor')

