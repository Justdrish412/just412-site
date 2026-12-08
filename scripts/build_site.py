#!/usr/bin/env python3
"""Package only the current public website, excluding prototypes and repository notes."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import re,shutil
ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'dist'
ENTRY=['.nojekyll','index.html','about.html','still-becoming.html','im-steel-here.html','404.html','robots.txt','sitemap.xml','_headers','_redirects','assets/fonts/anton-OFL.txt','assets/fonts/dm-sans-OFL.txt','assets/fonts/SOURCES.md']
class Refs(HTMLParser):
    def __init__(self,s):
        super().__init__();self.refs=set();self.feed(s)
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if t in ['img','script','source'] and a.get('src'):self.refs.add(a['src'])
        if t=='link' and a.get('rel')!='canonical' and a.get('href'):self.refs.add(a['href'])
        if a.get('srcset'):
            self.refs.update(x.strip().split()[0] for x in a['srcset'].split(','))
def build():
    if DEST.exists():shutil.rmtree(DEST)
    pending=list(ENTRY);seen=set()
    while pending:
        relative=pending.pop();url=urlsplit(relative)
        if url.scheme or url.netloc:continue
        relative=url.path.lstrip('/')
        if not relative or relative in seen:continue
        p=ROOT/relative
        if not p.is_file():raise FileNotFoundError(relative)
        seen.add(relative);target=DEST/relative;target.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,target)
        if p.suffix=='.html':pending.extend(Refs(p.read_text()).refs)
        elif p.suffix=='.css':
            for path in re.findall(r'url\([\"\']?([^\)\"\']+)',p.read_text()):
                pending.append(str(p.parent.relative_to(ROOT)/path))
    print(f'Packaged {len(seen)} public files into dist; prototypes, notes, tools, and unused assets excluded.')
if __name__=='__main__':build()
