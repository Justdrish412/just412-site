#!/usr/bin/env python3
"""Loopback-only QA server modelling the project's Pages aliases/redirects.

This is a local emulator, not proof of Cloudflare edge behavior or a hosted gate.
"""
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import argparse,os
ROOT=Path(__file__).resolve().parents[1]
class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
        path=urlsplit(self.path).path
        rules=[line.split() for line in (ROOT/'_redirects').read_text().splitlines() if line.strip() and not line.startswith('#')]
        for source,target,code in rules:
            if source==path:
                self.send_response(int(code));self.send_header('Location',target);self.end_headers();return
        if path in ['/about','/still-becoming','/im-steel-here']:self.path=path+'.html'
        if path in ['/docs','/scripts','/tests'] or path.startswith(('/docs/','/scripts/','/tests/','/.git')):
            self.send_error(404);return
        local=ROOT/self.path.split('?',1)[0].lstrip('/')
        if not local.exists() and path!='/':
            self.send_response(404);self.send_header('Content-Type','text/html; charset=utf-8');self.end_headers();self.wfile.write((ROOT/'404.html').read_bytes());return
        super().do_GET()
    def end_headers(self):
        self.send_header('X-Robots-Tag','noindex, nofollow')
        super().end_headers()
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--port',type=int,default=8765);p.add_argument('--directory',type=Path,default=ROOT);a=p.parse_args();ROOT=a.directory.resolve()
    os.chdir(ROOT);ThreadingHTTPServer(('127.0.0.1',a.port),Handler).serve_forever()
