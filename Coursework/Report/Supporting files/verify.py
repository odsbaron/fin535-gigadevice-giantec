"""Final document and data checks. Run with uv run --no-project --with pymupdf --with python-docx python verify.py"""
from analysis import *
import pymupdf,subprocess,re,unicodedata,zipfile
from docx import Document
from lxml import etree
def compact(s):
    return re.sub(r'\s+','',unicodedata.normalize('NFKC',s)).replace('\u00ad','')
def val(x,n=0):
    return f'{x:,.{n}f}'.replace('-','−')
summary=[]
def log(m):print(m);summary.append(m)
for mask,num_pages,table_count in [('FIN*.docx',22,23),('Group3*.docx',2,2)]:
    word=next(here.parent.glob(mask))
    en=mask.startswith('FIN')
    pdf=pymupdf.open(word.with_suffix('.pdf'))
    wd=Document(word)
    assert len(pdf)==num_pages
    assert len(wd.tables)==table_count,(len(wd.tables),table_count)
    assert wd.core_properties.author=='Group3'
    headings=(here/(word.stem+'.headings.txt')).read_text().splitlines()
    assert len(headings)==len(pdf)
    whole=''.join(page.get_text() for page in pdf)
    assert 'Group 4' not in whole and 'Group4' not in whole
    for i,(h,page) in enumerate(zip(headings,pdf)):
        assert compact(h) in compact(page.get_text()),(i,h,page.get_text()[:150])
        for x,y,x1,y1,*_ in page.get_text('words'):
            assert 28<x and x1<584 and y>13 and y1<780,(x,y,x1,y1)
    with zipfile.ZipFile(word) as z:
        assert z.testzip() is None
        for name in ['word/document.xml','word/styles.xml']:
            xml=z.read(name)
            assert b'w:eastAsia="Kaiti SC"' in xml
        if en:
            tree=etree.fromstring(z.read('word/document.xml'))
            paragraphs=[''.join(p.itertext()) for p in tree.xpath('//*[local-name()="p"]')]
            full=compact(whole)
            omitted=[s for s in paragraphs if len(s)>0 and compact(s) not in full]
            assert not omitted,omitted[:4]
            html={x.attrib.get('Target') for x in etree.fromstring(z.read('word/_rels/document.xml.rels')) if 'hyperlink' in x.attrib.get('Type','')}
            uri={link.get('uri') for p in pdf for link in p.get_links()}
            assert len(uri)==60 and uri==html,(uri-html,html-uri)
            assert len(wd.inline_shapes)==2
            assert all(x in whole for x in ['46.6277%','39.6873%','4,040','1.077bn','1.135bn','81.107','80.988','5.31%','19.36%','40.1466%','47.0403%'])
            log(f'English text coverage {len(paragraphs)} Word paragraphs and cells matched in PDF. Two figures and {len(uri)} unique hyperlink targets checked.')
            assert {p.number+1 for p in pdf if p.get_image_info()}=={10,15}
            for i,(key,dec) in enumerate([('GigaDevice',0),('Giantec',1)]):
                yr=wd.tables[5+2*i]
                for row,raw in zip(yr.rows[1:],[y for y in annual if y[:2]==[key,'Base']]):
                    assert [c.text for c in row.cells]==[str(raw[2])]+[val(x,dec) for x in raw[3:-1]]
            for j,sid in enumerate(['未证收益置零计成本','机会各半','极有利全新增'],1):
                s=S[sid];C,x,r,post,p,t,h,cap=deal(s)
                vals=[a*A,b*T,s,a*A+b*T+s,C,post,p,t,h,cap]
                for i,v in enumerate(vals,1):
                    actual=wd.tables[15].rows[i].cells[j].text
                    assert actual==val(v,2 if i in [7,8,10] else 0),(actual,v)
            for i,row in enumerate(wd.tables[16].rows[1:]):
                av,bv,sid=[(a,b,'Costs only'),(a,b,'Stretch'),(a,values['Giantec','Upside'],'Mixed'),(a,values['Giantec','Upside'],'Stretch'),(values['GigaDevice','Upside'],values['Giantec','Upside'],'Stretch'),(I,F,'Stretch')][i]
                s=S[sc[sid]]; C,x,r,post,p,t,h,cap=deal(s,av=av,bv=bv)
                assert [z.text.lstrip('+') for z in row.cells[1:]]==[val(av,2),val(bv,2),val(s),val(h),val(t,2)]
            for i,row in enumerate(wd.tables[17].rows[1:]):
                m=[0,3,6][i]; cap=ceiling(m)
                assert [z.text.lstrip('+') for z in row.cells[1:]]==[val(m*reserve),val(cap*Q*T),f'{cap:.4%}',val((cap-.5)*Q*T)]
        else:
            assert all(v in whole for v in ['57.88','25.86','55.81','81.98','125.66','39.6873%','46.6277%','10.77','81.107','11.35','80.988','5.31%','19.36%','40.1466%','81.003'])
    fonts=subprocess.check_output(['pdffonts',str(word.with_suffix('.pdf'))],text=True).splitlines()[2:]
    assert all('yes yes' in r for r in fonts)
    fs={r.split()[0].split('+')[-1] for r in fonts}
    assert ('TimesNewRomanPSMT' in fs if en else {'STKaitiSC-Regular','STKaitiSC-Bold'}<=fs)
    log(f'{word.stem}  •  {len(pdf)} pages, {len(wd.tables)} editable tables, titles and page bounds passed. Embedded fonts '+', '.join(sorted(fs)))
log('Recalculated 720 combinations of terms and assumptions, 30 annual cash flows and both standalone equity valuations in all three operating cases. Checked displayed values in Tables 6, 8, 16, 17 and 18 against the model.')
log('These checks verify transcription, arithmetic and rendering. They do not validate customer orders or confer instructor, shareholder or regulatory approval.')
(here/'Validation.txt').write_text('\n'.join(summary)+'\n')

