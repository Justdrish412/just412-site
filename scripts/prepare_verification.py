#!/usr/bin/env python3
"""Add real, public ownership-verification tokens without fake placeholders.

Example: python scripts/prepare_verification.py --google TOKEN --bing TOKEN
Creates staged source edits only. Review, run checks, and deploy separately.
"""
from pathlib import Path
import argparse,html,re
ROOT=Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser();p.add_argument('--google');p.add_argument('--bing');args=p.parse_args()
if not(args.google or args.bing):p.error('Supply a real Google and/or Bing verification token.')
for value in [args.google,args.bing]:
    if value is not None and (not value.strip() or len(value)>512 or any(c.isspace() for c in value)):
        p.error('Pass only the public token value, not the complete meta tag.')
for filename in ['index.html','about.html','still-becoming.html','im-steel-here.html']:
    path=ROOT/filename;s=path.read_text()
    for name,value in [('google-site-verification',args.google),('msvalidate.01',args.bing)]:
        if value is None:continue
        tag=f'    <meta name="{name}" content="{html.escape(value,quote=True)}">'
        pattern=r'^\s*<meta name="'+re.escape(name)+r'"[^>]*>\n'
        if re.search(pattern,s,re.M):s=re.sub(pattern,tag+'\n',s,count=1,flags=re.M)
        else:s=s.replace('    <meta charset="utf-8">','    <meta charset="utf-8">\n'+tag,1)
    path.write_text(s)
print('Real verification tokens added to staged HTML. Run checks and build before deployment.')
