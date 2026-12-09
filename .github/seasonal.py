#!/usr/bin/env python3
"""Prepare a static site with a calendar-based presentation default."""
import argparse
from datetime import datetime
from pathlib import Path
import re
import shutil
from zoneinfo import ZoneInfo
import zipfile

PATTERN = re.compile(r'(<input\b[^>]*\bname="document-weather"[^>]*>)')

def season(month):
    return ('snow','snow','sakura','sakura','sakura','off','off','off','leaves','leaves','leaves','snow')[month-1]

def prepare(root, month):
    mode = season(month)
    count = 0
    for p in root.rglob('*.html'):
        text = p.read_text(encoding='utf-8')
        matches = PATTERN.findall(text)
        if not matches:
            continue
        assert len(matches) == 4 and sum(f'value="{mode}"' in t for t in matches)==1, p
        def choose(m):
            tag = re.sub(r'\schecked(?:="checked"|="")?(?=\s|/?>)', '', m[0])
            if f'value="{mode}"' in tag:
                tag = tag.replace(' autocomplete=', ' checked autocomplete=',1)
            return tag
        p.write_text(PATTERN.sub(choose,text),encoding='utf-8')
        count += 1
    assert count, 'no documents found'
    archive = root/'downloads/site-offline.zip'
    perf = root/'performance.html'
    text = perf.read_text(encoding='utf-8')
    files = [p for p in root.rglob('*') if p.is_file() and p not in (archive,perf) and '.github' not in p.relative_to(root).parts and '.git' not in p.relative_to(root).parts]
    metrics = {'homepage html':f'{(root/"index.html").stat().st_size:,} bytes','shared stylesheet':f'{(root/"style.css").stat().st_size:,} bytes','all inventoried static files':f'{sum(p.stat().st_size for p in files):,} bytes','html documents (excluding this page)':str(sum(p.suffix=='.html' for p in files))}
    for name,value in metrics.items():
        text = re.sub(r'(<th scope="row">'+re.escape(name)+r'</th><td>)[^<]+',lambda m:m[1]+value,text)
    perf.write_text(text,encoding='utf-8')
    with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
        for p in sorted(files+[perf]):
            z.write(p,p.relative_to(root))
    print(f'{count} documents: {mode}')

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('source',type=Path)
    parser.add_argument('destination',type=Path)
    parser.add_argument('--month',type=int,choices=range(1,13))
    args=parser.parse_args()
    src,dst=args.source.resolve(),args.destination.resolve()
    if src==dst or src in dst.parents:
        parser.error('destination must be outside the source tree')
    if dst.exists():
        parser.error('destination already exists')
    shutil.copytree(src,dst,ignore=shutil.ignore_patterns('.git','.github','__pycache__'))
    prepare(dst,args.month or datetime.now(ZoneInfo('America/New_York')).month)

if __name__=='__main__':
    main()
