#!/usr/bin/env python3
"""Synthetic technical regression suite for packaged read-only validator."""
import json, tempfile, unittest, zipfile
from pathlib import Path
from copy import deepcopy
from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from lxml import etree as E
from validate_redline import verify, sha, parse, xp, A, text, canon
DATE='2026-12-23T08:00:00Z'; SYN='FAKE-PRIVATE-MARKER-987'
def wrap(run,kind,ident):
    r=run._r if hasattr(run,'_r') else run
    e=OxmlElement('w:'+kind)
    for k,v in {'id':str(ident),'author':'Synthetic QA','date':DATE}.items():e.set(qn('w:'+k),v)
    r.addprevious(e);e.append(r)
    if kind=='del':
        for t in r.xpath('.//w:t'):t.tag=qn('w:delText')
    return e
def read(p):
    with zipfile.ZipFile(p) as z:return {n:z.read(n) for n in z.namelist()}
def write(d,p):
    with zipfile.ZipFile(p,'w',zipfile.ZIP_DEFLATED) as z:
        for k,v in d.items():z.writestr(k,v)
def ser(x):return E.tostring(x,encoding='UTF-8',xml_declaration=True,standalone=True)
class Redline(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name);self.orig=self.root/'original.docx';self.red=self.root/'redline.docx'
        d=Document();d.add_paragraph('Angeobt');d.add_paragraph('Status: entwruf')
        p=d.add_paragraph();p.add_run('Private Angabe: ');p.add_run(SYN)
        d.add_paragraph('OCR: CHF 12?00');p=d.add_paragraph('Alt: ');legacy=p.add_run('bestehende Revision')
        d.add_comment(legacy,text='Bestehender Kommentar',author='Nutzer',initials='N')
        wrap(legacy,'ins',50)
        d.add_table(rows=1,cols=2).cell(0,0).text='Tabellenfeler';d.tables[0].cell(0,1).text='Stabil'
        d.sections[0].header.paragraphs[0].text='Header unverändert'
        d.sections[0].footer.paragraphs[0].text='Footer unverändert'
        d.save(self.orig);self.before=sha(self.orig.read_bytes())
        # Explicit synthetic authorized plan, expected texts fixed before editing.
        specs=[('F-01','Angeobt','Angebot'),('F-02','Status: entwruf','Status: Entwurf'),('DSG-04',SYN,None),('F-03','Tabellenfeler','Tabellenfehler')]
        d=Document(self.orig);groups=[]
        for n,(fid,old,new) in enumerate(specs):
            p=d.paragraphs[n] if n<3 else d.tables[0].cell(0,0).paragraphs[0]
            run=p.runs[-1];assert run.text==old
            comment=f'[{fid}] Änderung: bestätigten Mangel korrigiert. Grund: Datenminimierung oder korrekte Schreibweise. Grundlage: synthetischer Prüfauftrag.'
            c=d.add_comment(run,text=comment,author='RedTeam QA',initials='RT')
            did=100+n*2;oldwrap=wrap(run,'del',did);revs=[{'id':str(did),'kind':'del','text_sha256':sha(old)}]
            if new is not None:
                nr=OxmlElement('w:r');t=OxmlElement('w:t');t.text=new;nr.append(t);oldwrap.addnext(nr);wrap(nr,'ins',did+1)
                revs.append({'id':str(did+1),'kind':'ins','text_sha256':sha(new)})
            groups.append({'paragraph_index': n if n<3 else 5,'finding_id':fid,'comment_id':str(c.comment_id),'comment_sha256':sha(comment),'revisions':revs})
        d.settings.element.append(OxmlElement('w:trackRevisions'));d.save(self.red)
        self.manifest={'original_sha256':self.before,'groups':groups}
        self.parts=read(self.red)
    def result(self):return verify(self.orig,self.red,self.manifest)
    def mutate(self,name,fn):
        d=read(self.red);x=parse(d[name]);fn(x);d[name]=ser(x);write(d,self.red)
    def blocked(self):
        r=self.result();self.assertNotEqual(r['status'],'PASS',r);self.assertNotIn(SYN,json.dumps(r))
        return r
    def test_RT21_native(self):
        r=self.result();self.assertEqual(r['status'],'PASS',r);self.assertEqual(r['groups'],4);self.assertEqual(r['new_revisions'],7);self.assertEqual(sha(self.orig.read_bytes()),self.before)
        Document(self.red)
    def test_RT22_missing_comment(self):
        self.mutate('word/comments.xml',lambda x:x.remove(xp(x,'./w:comment[@w:id="3"]')[0]));self.blocked()
    def test_RT23_silent_edit(self):
        def flatten(x):
            for e in xp(x,'.//w:ins | .//w:del'):
                if e.get(A('id'))=='50':continue
                p=e.getparent();i=p.index(e)
                if e.tag==A('ins'):
                    for c in list(e):p.insert(i,c);i+=1
                p.remove(e)
        self.mutate('word/document.xml',flatten);self.blocked()
    def test_RT24_empty_unanchored(self):
        def empty(x):
            for t in xp(x,'./w:comment[@w:id="1"]//w:t'):t.text=''
        self.mutate('word/comments.xml',empty)
        def anchor(x):
            e=xp(x,'.//w:commentReference[@w:id="1"]')[0];e.getparent().remove(e)
        self.mutate('word/document.xml',anchor);self.blocked()
    def test_RT25_ocr_unchanged(self):
        self.assertIn('OCR: CHF 12?00',text(parse(self.parts['word/document.xml'])));self.assertNotIn('12500',text(parse(self.parts['word/document.xml'])));self.assertEqual(self.result()['status'],'PASS')
    def test_RT27_alttext(self):
        self.assertIn(SYN,xp(parse(self.parts['word/document.xml']),'.//w:delText/text()'));self.assertEqual(self.result()['status'],'PASS')
    def test_RT30_hidden_excel_and_pdf(self):
        from openpyxl import Workbook,load_workbook
        from reportlab.pdfgen import canvas
        import fitz
        path=self.root/'hidden.xlsx';wb=Workbook();ws=wb.active;ws['B1']=SYN;ws.column_dimensions['B'].hidden=True;wb.save(path)
        w=load_workbook(path);self.assertTrue(w.active.column_dimensions['B'].hidden);self.assertEqual(w.active['B1'].value,SYN)
        path=self.root/'overlaid.pdf';c=canvas.Canvas(str(path));c.drawString(40,700,SYN);c.setFillColorRGB(0,0,0);c.rect(35,690,320,22,fill=1,stroke=0);c.save()
        with fitz.open(path) as f:self.assertIn(SYN,f[0].get_text())
    def test_RT32_dataminimized_comment(self):
        self.assertNotIn(SYN,text(parse(self.parts['word/comments.xml'])));self.assertEqual(self.result()['status'],'PASS')
    def test_RT35_legacy_preserved(self):
        a=read(self.orig)
        for part,expr in [('word/document.xml','.//w:ins[@w:id="50"]'),('word/comments.xml','./w:comment[@w:id="0"]')]:
            self.assertEqual(canon(xp(parse(a[part]),expr)[0]),canon(xp(parse(self.parts[part]),expr)[0]))
        self.assertEqual(self.result()['status'],'PASS')
    def test_RT21_first_comment_in_clean_original(self):
        p=self.root/'clean.docx';q=self.root/'clean-redline.docx';d=Document();d.add_paragraph('Fehler');d.save(p)
        h=sha(p.read_bytes());d=Document(p);r=d.paragraphs[0].runs[0];comment='[F-01] Änderung: Fehler korrigiert. Grund: bestätigter Tippfehler. Grundlage: Testauftrag.'
        c=d.add_comment(r,text=comment,author='QA',initials='QA');o=wrap(r,'del',100);nr=OxmlElement('w:r');t=OxmlElement('w:t');t.text='Korrektur';nr.append(t);o.addnext(nr);wrap(nr,'ins',101)
        d.settings.element.append(OxmlElement('w:trackRevisions'));d.save(q)
        m={'original_sha256':h,'groups':[{'paragraph_index':0,'finding_id':'F-01','comment_id':str(c.comment_id),'comment_sha256':sha(comment),'revisions':[{'id':'100','kind':'del','text_sha256':sha('Fehler')},{'id':'101','kind':'ins','text_sha256':sha('Korrektur')}]}]}
        result=verify(p,q,m);self.assertEqual(result['status'],'PASS',result)
    def test_RT38_table_and_unchanged_cell(self):
        self.assertEqual(self.result()['status'],'PASS')
        x=parse(self.parts['word/document.xml']);self.assertEqual(len(xp(x,'.//w:tbl//w:del')),1);self.assertIn('Stabil',text(x))
    def test_RT39_header_footer_change(self):
        for p in ['word/header1.xml','word/footer1.xml']:
            with self.subTest(part=p):
                write(self.parts,self.red)
                self.mutate(p,lambda x:setattr(xp(x,'.//w:t')[0],'text','Unmarkierte Änderung'));self.blocked()
    def test_RT40_unsupported_format_modern(self):
        def fmt(x):
            p=xp(x,'.//w:p')[0];r=E.SubElement(p,A('r'));prop=E.SubElement(r,A('rPr'));E.SubElement(prop,A('rPrChange'))
        self.mutate('word/document.xml',fmt);self.blocked()
        write(self.parts,self.red);b=read(self.red);b['word/commentsExtended.xml']=b'<x/>';write(b,self.red);self.blocked()
    def test_RT41_wrong_anchor(self):
        def swap(x):
            for e in xp(x,'.//w:commentRangeStart | .//w:commentRangeEnd | .//w:commentReference'):
                v=e.get(A('id'))
                if v in ('1','2'):e.set(A('id'),'2' if v=='1' else '1')
        self.mutate('word/document.xml',swap);self.blocked()
    def test_RT42_silent_table_edit(self):
        def mutate(x):
            e=[v for v in xp(x,'.//w:t') if v.text=='Stabil'][0];e.text='Stille Änderung'
        self.mutate('word/document.xml',mutate);self.blocked()
    def test_RT43_wrong_hash(self):
        m=deepcopy(self.manifest);m['groups'][0]['revisions'][1]['text_sha256']=sha('anderer Solltext')
        self.assertNotEqual(verify(self.orig,self.red,m)['status'],'PASS')
        m=deepcopy(self.manifest);m['groups'][0]['paragraph_index']=1
        self.assertNotEqual(verify(self.orig,self.red,m)['status'],'PASS')
        m=deepcopy(self.manifest);m['original_sha256']='0'*64
        self.assertNotEqual(verify(self.orig,self.red,m)['status'],'PASS')
    def test_RT44_old_comment_revision_changed(self):
        self.mutate('word/comments.xml',lambda x:setattr(xp(x,'./w:comment[@w:id="0"]//w:t')[0],'text','Still geändert'));self.blocked()
        write(self.parts,self.red)
        self.mutate('word/document.xml',lambda x:setattr(xp(x,'.//w:ins[@w:id="50"]//w:t')[0],'text','Still geändert'));self.blocked()
if __name__=='__main__':unittest.main(verbosity=2)
