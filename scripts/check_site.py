#!/usr/bin/env python3
"""Dependency-free checks for the public static pages; optional read-only live checks."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
from urllib.robotparser import RobotFileParser
import argparse, hashlib, json, re, sys, urllib.request, xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASE = 'https://just412.com'
PAGES = {'index.html':'/', 'about.html':'/about', 'still-becoming.html':'/still-becoming', 'im-steel-here.html':'/im-steel-here'}
SLUGS = ['still-becoming-hoodie-womans','still-becoming-hoodie','im-steel-here','im-steel-here-away-colors-oversized','im-steel-here-home-colors-standard-fit','im-steel-here-away-colors-standard-fit']
LOGO_SHA = '37406a04af09f6de651b5ef8fbc2ee4cb65c930b3d01bc9e2d166d06e2929681'

class Page(HTMLParser):
    def __init__(self, text):
        super().__init__(convert_charrefs=True); self.tags=[]; self.ids=set(); self.headings=[]; self.schemas=[]; self.h=None; self.ld=False;self.buffer=''
        self.feed(text)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs);self.tags.append((tag,a))
        if 'id' in a: self.ids.add(a['id'])
        if re.fullmatch('h[1-6]',tag): self.h=[int(tag[1]),'']
        if tag=='script' and a.get('type')=='application/ld+json': self.ld=True;self.buffer=''
    def handle_endtag(self,tag):
        if self.h and tag=='h'+str(self.h[0]):self.headings.append(self.h);self.h=None
        if tag=='script' and self.ld:self.schemas.append(json.loads(self.buffer));self.ld=False
    def handle_data(self,text):
        if self.h:self.h[1]+=text
        if self.ld:self.buffer+=text
    def attrs(self,tag,key=None,value=None):
        return [a for t,a in self.tags if t==tag and (key is None or a.get(key)==value)]

def check():
    count=0
    def require(condition,message):
        nonlocal count
        if not condition:raise AssertionError(message)
        count+=1
    allpages={n:Page((ROOT/n).read_text()) for n in PAGES}
    for filename,p in allpages.items():
        path=PAGES[filename]
        require(len(p.attrs('title'))==1,f'{filename}: one title')
        require(len(p.attrs('meta','name','description'))==1,f'{filename}: unique description')
        require(len([h for h in p.headings if h[0]==1])==1,f'{filename}: one H1')
        require(all(b[0]<=a[0]+1 for a,b in zip(p.headings,p.headings[1:])),f'{filename}: skipped heading level')
        require(p.attrs('link','rel','canonical')==[{'rel':'canonical','href':BASE+path}],f'{filename}: canonical mismatch')
        robots=p.attrs('meta','name','robots')[0]['content']
        require('noindex' not in robots and 'nofollow' not in robots,f'{filename}: public indexing blocked')
        require(p.attrs('meta','property','og:url')[0]['content']==BASE+path,f'{filename}: OG URL mismatch')
        require(p.attrs('meta','name','twitter:card')[0]['content']=='summary_large_image',f'{filename}: sharing card')
        for a in p.attrs('img'):require('alt' in a,f'{filename}: missing alt')
        require(len(p.schemas)==1,f'{filename}: one schema graph')
        graph=p.schemas[0]['@graph'];types={n['@type'] for n in graph}
        require({'Organization','Brand','WebSite'}<=types,f'{filename}: missing brand schema')
        require(not any(n.get('@type') in ['Product','Offer','AggregateRating','Review'] for n in graph),f'{filename}: unsupported commerce schema')
        brand=next(n for n in graph if n['@type']=='Brand')
        organization=next(n for n in graph if n['@type']=='Organization')
        require(brand['slogan']=='Built By Grace.',f'{filename}: inconsistent brand')
        require(brand.get('description')==organization['description'],f'{filename}: inconsistent brand description')
        for site in [n for n in graph if n['@type']=='WebSite']:
            require(site.get('about')=={'@id':BASE+'/#brand'} and site['publisher']=={'@id':BASE+'/#organization'},f'{filename}: inconsistent official website relationship')
        for tag,a in p.tags:
            for attr in (['href'] if tag in ['a','link'] else ['src'] if tag in ['img','script'] else []):
                link=a.get(attr,'');url=urlsplit(link)
                if url.scheme or url.netloc or not link:continue
                target=unquote(url.path)
                local=ROOT/(target.lstrip('/') if target.startswith('/') else target)
                if not target:local=ROOT/filename
                if target=='/':local=ROOT/'index.html'
                if not local.exists() and not local.suffix:local=local.with_suffix('.html')
                require(local.is_file(),f'{filename}: missing local {link}')
                if url.fragment and local.suffix=='.html':
                    other=allpages.get(local.name) or Page(local.read_text())
                    require(url.fragment in other.ids,f'{filename}: missing anchor {link}')
        for script in p.schemas:
            require('example.com' not in json.dumps(script),f'{filename}: placeholder schema')
    robot=RobotFileParser();robot.parse((ROOT/'robots.txt').read_text().splitlines())
    for agent in ['Googlebot','Googlebot-Image','Google-InspectionTool','Google-Site-Verification','bingbot','OAI-SearchBot','ChatGPT-User','PerplexityBot','Perplexity-User','Claude-SearchBot','Claude-User','DuckAssistBot','MistralAI-User','facebookexternalhit','Twitterbot']:
        for path in PAGES.values():require(robot.can_fetch(agent,BASE+path),f'{agent} cannot fetch {path}')
        for path in ['/docs/deployment-checklist.md','/scripts/check_site.py','/tests/check.py','/assets/film-sources/source.mp4']:
            require(not robot.can_fetch(agent,BASE+path),f'{agent}: private source path allowed: {path}')
    for agent in ['GPTBot','Google-Extended','Google-CloudVertexBot','Applebot-Extended','ClaudeBot','CCBot','Bytespider','meta-externalagent','FacebookBot','unknown-training-bot']:
        require(not robot.can_fetch(agent,BASE+'/'),f'{agent}: training default changed')
    sitemap=ET.parse(ROOT/'sitemap.xml');urls={e.text for e in sitemap.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')}
    require(urls=={BASE+p for p in PAGES.values()},'Sitemap must contain exactly the canonical public pages')
    home=allpages['index.html']
    cards=home.attrs('article','class','drop-card')
    require([a['data-slug'] for a in cards]==SLUGS,'Expected six exact public listings in order')
    for slug in SLUGS:
        expected='https://just412-shop.fourthwall.com/products/'+slug
        require(any(a.get('href')==expected and 'drop-shop' in a.get('class','') for a in home.attrs('a')),f'{slug}: missing purchase link')
    require(hashlib.sha256((ROOT/'assets/just412-logo.png').read_bytes()).hexdigest()==LOGO_SHA,'Approved logo changed')
    for old in ['about-preview','just412-preview','film-preview']:
        require(any(line.startswith('/'+old+' ') for line in (ROOT/'_redirects').read_text().splitlines()),f'{old}: missing redirect')
    print(json.dumps({'status':'passed','assertions':count,'pages':len(PAGES),'products':len(SLUGS),'sitemap_urls':len(urls)},indent=2))

def live():
    """HTTP smoke test only; a user-agent header cannot establish verified-bot access."""
    urls=[BASE+p for p in PAGES.values()]+[BASE+'/robots.txt',BASE+'/sitemap.xml','https://www.just412.com/','https://just412-shop.fourthwall.com/']
    urls += ['https://just412-shop.fourthwall.com/products/'+s for s in SLUGS]
    failures=[]
    for url in urls:
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Just412 audit (read-only)'}),timeout=20) as res:
                body=res.read(); result={'url':url,'final_url':res.url,'status':res.status,'x_robots_tag':res.headers.get('X-Robots-Tag'),'bytes':len(body)}
                if res.status!=200:failures.append(url)
                if url in [BASE+p for p in PAGES.values()] and (b'noindex' in body.lower() or 'noindex' in (res.headers.get('X-Robots-Tag') or '').lower()):failures.append(url)
        except Exception as e:result={'url':url,'error':str(e)};failures.append(url)
        print(json.dumps(result))
    if failures:raise SystemExit('Live checks unresolved: '+str(len(set(failures))))

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--live',action='store_true');args=parser.parse_args()
    check()
    if args.live:live()
