#!/usr/bin/env python3
"""Fail-closed read-only DOCX text-redline gate. Python 3 + lxml.
Usage: python validate_redline.py ORIGINAL REDLINE MANIFEST.json
Exit 0 PASS; 1 FAIL/UNSUPPORTED; 2 dependency/CLI error.
Only simple main-story run insertions/deletions, including table-cell paragraphs.
No raw document text or manifest hashes in diagnostic messages.
"""
import argparse, hashlib, json, re, sys, zipfile
from copy import deepcopy
from pathlib import Path
try:
    from lxml import etree as E
except ImportError:
    print('{"status":"UNSUPPORTED","errors":["lxml dependency unavailable"]}')
    sys.exit(2)
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
A=lambda n:'{'+W+'}'+n
NS={'w':W}
def xp(e,x): return e.xpath(x,namespaces=NS)
def parse(b): return E.fromstring(b,parser=E.XMLParser(resolve_entities=False,no_network=True,load_dtd=False))
def canon(e): return E.tostring(e,method='c14n',exclusive=True)
def sha(v): return hashlib.sha256(v if isinstance(v,bytes) else v.encode()).hexdigest()
def text(e): return ''.join(xp(e,'.//w:t/text() | .//w:delText/text()'))
def pack(p):
    with zipfile.ZipFile(p) as z:
        if len(set(z.namelist()))!=len(z.namelist()) or sum(i.file_size for i in z.infolist())>200_000_000 or z.testzip(): raise ValueError('invalid package')
        return {n:z.read(n) for n in z.namelist()}
def keyed(root,expr):
    els=xp(root,expr); out={e.get(A('id')):e for e in els}
    if len(out)!=len(els) or None in out: raise ValueError('nonunique/missing IDs')
    return out
def eq_parts(a,b,name,remove=lambda e:None):
    x=parse(a[name]);y=parse(b[name]);remove(x);remove(y);return canon(x)==canon(y)
def strip_new_comment(doc,ids):
    for e in xp(doc,'.//w:commentRangeStart | .//w:commentRangeEnd | .//w:commentReference'):
        if e.get(A('id')) in ids:
            p=e.getparent();p.remove(e)
            if p.tag==A('r') and all(c.tag==A('rPr') for c in p):p.getparent().remove(p)
def undo(doc,ids):
    for e in xp(doc,'.//w:ins | .//w:del'):
        if e.get(A('id')) not in ids:continue
        p=e.getparent();i=p.index(e)
        if e.tag==A('del'):
            for c in list(e):
                for t in xp(c,'.//w:delText'):t.tag=A('t')
                p.insert(i,c);i+=1
        p.remove(e)
def verify(original,redline,manifest):
    errors=[];unsupported=[]
    def req(x,msg):
        if not x:errors.append(msg)
    def uns(x,msg):
        if not x:unsupported.append(msg)
    try:
        original=Path(original);redline=Path(redline)
        req(original.resolve()!=redline.resolve(),'original and redline must be separate')
        req(sha(original.read_bytes())==manifest['original_sha256'],'original hash mismatch')
        a=pack(original);b=pack(redline)
        d='word/document.xml';c='word/comments.xml';s='word/settings.xml';r='word/_rels/document.xml.rels';t='[Content_Types].xml'
        allow={d,c,s,r,t}
        for n in set(a)|set(b):
            if n not in allow:uns(n in a and n in b and a[n]==b[n],'other package part changed; not supported')
        orig=parse(a[d]);edit=parse(b[d]);oc=parse(a[c]) if c in a else E.Element(A('comments'),nsmap=NS);ec=parse(b[c])
        oldrev=keyed(orig,'.//w:ins | .//w:del');allrev=keyed(edit,'.//w:ins | .//w:del')
        oldcom=keyed(oc,'./w:comment');allcom=keyed(ec,'./w:comment')
        # Reject any unimplemented tracked structure, even if existing, rather than certify it.
        extra='.//w:rPrChange | .//w:pPrChange | .//w:tblPrChange | .//w:trPrChange | .//w:tcPrChange | .//w:sectPrChange | .//w:tblGridChange | .//w:moveFrom | .//w:moveTo | .//w:cellIns | .//w:cellDel | .//w:cellMerge'
        uns(not xp(orig,extra) and not xp(edit,extra),'unsupported revision structure')
        uns(not any('commentsextended' in n.lower() or 'commentsids' in n.lower() or 'commentsextensible' in n.lower() or 'people.xml' in n.lower() for n in set(a)|set(b)),'modern comment metadata unsupported')
        groups=manifest['groups'];req(isinstance(groups,list) and bool(groups),'empty change plan')
        declared_rev=[];declared_com=[]
        for i,g in enumerate(groups,1):
            label=f'group {i}'
            fid=g['finding_id'];cid=str(g['comment_id']);revs=g['revisions']
            req(bool(re.fullmatch(r'(?:F|DSG)-[0-9]+',fid)),label+': invalid finding id')
            if not re.fullmatch(r'[0-9]+',cid): raise ValueError('invalid comment ID')
            declared_com.append(cid)
            req(bool(revs),label+': no revisions')
            ridlist=[]
            for v in revs:
                rid=str(v['id'])
                if not re.fullmatch(r'[0-9]+',rid): raise ValueError('invalid revision ID')
                ridlist.append(rid);declared_rev.append(rid)
                req(rid not in oldrev,label+': existing revision reused')
                e=allrev.get(rid)
                if e is None:errors.append(label+': missing revision');continue
                kind=v['kind'];req(kind in ('ins','del') and e.tag==A(kind),label+': revision kind mismatch')
                req(e.get(A('author')) and e.get(A('date')),label+': missing author/date')
                uns(e.getparent().tag==A('p') and all(ch.tag==A('r') for ch in e) and all(ch.tag in (A('rPr'),A('t') if kind=='ins' else A('delText')) for run in e for ch in run),label+': unsupported run structure')
                req(sha(text(e))==v['text_sha256'],label+': revision text differs from approved plan')
                req(bool(xp(e,'.//w:delText' if kind=='del' else './/w:t')),label+': missing native text')
            req(cid not in oldcom,label+': existing comment reused')
            comment=allcom.get(cid)
            if comment is None:errors.append(label+': missing comment');continue
            ct=text(comment)
            req(all(re.search(pattern,ct) for pattern in [r'\['+re.escape(fid)+r'\]',r'Änderung:\s*\S',r'Grund:\s*\S',r'(?:Grundlage|Beleg):\s*\S']),label+': incomplete finding comment')
            req(sha(ct)==g['comment_sha256'],label+': comment differs from approved plan')
            start=xp(edit,f'.//w:commentRangeStart[@w:id="{cid}"]');end=xp(edit,f'.//w:commentRangeEnd[@w:id="{cid}"]');ref=xp(edit,f'.//w:commentReference[@w:id="{cid}"]')
            if len(start)!=1 or len(end)!=1 or len(ref)!=1:errors.append(label+': missing/nonunique comment anchor');continue
            p=start[0].getparent()
            if p.tag!=A('p') or end[0].getparent()!=p or ref[0].getparent().getparent()!=p:errors.append(label+': anchor not in same paragraph');continue
            paragraphs=xp(edit,'/w:document/w:body//w:p')
            req(type(g.get('paragraph_index')) is int and 0<=g['paragraph_index']<len(paragraphs) and paragraphs[g['paragraph_index']]==p,label+': wrong approved paragraph location')
            nodes=list(p);i0=nodes.index(start[0]);i1=nodes.index(end[0]);ir=nodes.index(ref[0].getparent())
            req(i0<i1<ir,label+': anchor order invalid')
            covered=[e.get(A('id')) for e in nodes[i0+1:i1] if e.tag in (A('del'),A('ins'))]
            req(covered==ridlist,label+': wrong revision group covered')
        req(len(declared_rev)==len(set(declared_rev)) and len(declared_com)==len(set(declared_com)),'duplicate declared IDs')
        req(set(allrev)==set(oldrev)|set(declared_rev),'unplanned/missing revision IDs')
        req(set(allcom)==set(oldcom)|set(declared_com),'unplanned/missing comment IDs')
        for k,e in oldrev.items():req(k in allrev and canon(e)==canon(allrev[k]),'existing revision altered')
        for k,e in oldcom.items():req(k in allcom and canon(e)==canon(allcom[k]),'existing comment altered')
        # Reject all new text revisions and strip new comment anchors. Compare *structure* to original.
        back=deepcopy(edit);strip_new_comment(back,set(declared_com));undo(back,set(declared_rev))
        req(canon(back)==canon(orig),'rejected structural projection differs from original (silent edit or run restructuring)')
        setting=parse(b[s]);tr=xp(setting,'./w:trackRevisions')
        req(len(tr)==1 and tr[0].get(A('val'),'1') not in ('0','false','off'),'tracking not enabled')
        def rmtracking(x):
            for e in xp(x,'./w:trackRevisions'):x.remove(e)
        uns(eq_parts(a,b,s,rmtracking),'settings other than tracking changed')
        rel=parse(b[r]);rels=[e for e in rel if e.get('Type','').endswith('/comments')]
        req(len(rels)==1 and rels[0].get('Target')=='comments.xml' and rels[0].get('TargetMode')!='External','invalid comments relationship')
        types=parse(b[t]);ct=[e for e in types if e.get('PartName')=='/word/comments.xml']
        req(len(ct)==1 and ct[0].get('ContentType')=='application/vnd.openxmlformats-officedocument.wordprocessingml.comments+xml','invalid comments content type')
        def rmrels(x):
            for e in list(x):
                if e.get('Type','').endswith('/comments'):x.remove(e)
        def rmtypes(x):
            for e in list(x):
                if e.get('PartName')=='/word/comments.xml':x.remove(e)
        uns(eq_parts(a,b,r,rmrels),'noncomment relationship changed')
        uns(eq_parts(a,b,t,rmtypes),'noncomment content types changed')
        req(sha(original.read_bytes())==manifest['original_sha256'],'original changed during validation')
        status='FAIL' if errors else 'UNSUPPORTED' if unsupported else 'PASS'
        return {'status':status,'errors':errors,'unsupported':unsupported,'groups':len(groups),'new_revisions':len(declared_rev),'new_comments':len(declared_com),'scope':'main-story simple text revisions; structural reject projection; approved text/comment hashes; no legal, privacy, rendering, Word UI or Cowork certification'}
    except Exception as e:
        # No paths, raw XML, document content or exception strings in diagnostics.
        return {'status':'FAIL','errors':['invalid or unsupported input: '+type(e).__name__],'unsupported':[]}
def main():
    p=argparse.ArgumentParser();p.add_argument('original');p.add_argument('redline');p.add_argument('manifest');args=p.parse_args()
    try: m=json.loads(Path(args.manifest).read_text())
    except Exception: print(json.dumps({'status':'FAIL','errors':['invalid manifest']}));return 1
    result=verify(args.original,args.redline,m);print(json.dumps(result,ensure_ascii=False,indent=2));return 0 if result['status']=='PASS' else 1
if __name__=='__main__':sys.exit(main())
