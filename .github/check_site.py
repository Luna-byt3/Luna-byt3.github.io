#!/usr/bin/env python3
"""Validate local destinations, anchors, archive inventory and feed/index parity."""
from collections import Counter
from datetime import date, datetime
from zoneinfo import ZoneInfo
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
import re
import sys
import xml.etree.ElementTree as ET

ROOT = Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).resolve().parent.parent).resolve()
errors=[]
class Page(HTMLParser):
    def __init__(self,path):
        super().__init__(convert_charrefs=True);self.ids=[];self.links=[];self.entries=[];self.current=None;self.capture=None;self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag in ('a','img','link','script','source'):
            v=a.get('href') or a.get('src')
            if v:self.links.append(v)
        if tag=='article' and 'entry' in a.get('class','').split():self.current={'id':a.get('id'),'date':None,'href':None,'title':'','summary':''}
        if self.current is not None:
            if tag=='time':self.current['date']=a.get('datetime')
            if tag=='small':self.capture='date'
            if tag=='h3':self.capture='title'
            if tag=='a' and self.capture=='title':self.current['href']=a.get('href')
            if tag=='p' and self.capture is None and not self.current['summary']:self.capture='summary'
    def handle_data(self,data):
        if self.current is not None and self.capture:
            k=self.capture;self.current[k]=(self.current.get(k) or '')+data
    def handle_endtag(self,tag):
        if tag in ('small','h3','p'):self.capture=None
        if tag=='article' and self.current is not None:self.entries.append(self.current);self.current=None;self.capture=None

pages={p:Page(p) for p in sorted(ROOT.rglob('*.html'))}
count=0
for p,s in pages.items():
    for id,n in Counter(s.ids).items():
        if n>1:errors.append(f'{p.relative_to(ROOT)} duplicate id: {id}')
    for link in s.links:
        u=urlsplit(link)
        if u.scheme or u.netloc:continue
        count+=1
        q=(ROOT/unquote(u.path).lstrip('/') if u.path.startswith('/') else p.parent/unquote(u.path)).resolve() if u.path else p
        if q.is_dir():q=q/'index.html'
        if not q.is_relative_to(ROOT) or not q.is_file():errors.append(f'{p.relative_to(ROOT)} missing {link}');continue
        if u.fragment and q.suffix=='.html' and unquote(u.fragment) not in pages[q].ids:errors.append(f'{p.relative_to(ROOT)} missing fragment {link}')
archive=[]
for year in (2023,2024,2025,2026):
    entries=pages[ROOT/f'archive-{year}.html'].entries
    dates=[x['date'] for x in entries]
    if dates!=sorted(dates):errors.append(f'{year}: archive dates out of order')
    for d in dates:
        try:
            if date.fromisoformat(d).year!=year:raise ValueError()
        except (ValueError,TypeError):errors.append(f'{year}: invalid archive date {d}')
    archive+=entries
journal=pages[ROOT/'journal.html'].entries;human=pages[ROOT/'feed.html'].entries
for item in archive:
    href=item['href']
    if not href or not (ROOT/href).is_file() or not any(x['href']==href for x in journal):errors.append(f"missing standalone notebook entry: {item['id']}")
if [(x['href'],x['title'],x['summary'],x['date']) for x in journal]!=[(x['href'],x['title'],x['summary'],x['date']) for x in human]:errors.append('human feed and journal listings differ')
ns={'a':'http://www.w3.org/2005/Atom'}
feed=ET.parse(ROOT/'feed.xml').getroot();entries=feed.findall('a:entry',ns)
links=[];ids=[]
for e in entries:
    href=e.find('a:link',ns).get('href');links.append(href);ids.append(e.findtext('a:id',namespaces=ns))
    matches=[a for a in journal if a['href']==href]
    if not matches or e.findtext('a:title',namespaces=ns)!=matches[0]['title'] or e.findtext('a:summary',namespaces=ns)!=matches[0]['summary'].strip():errors.append(f'Atom mismatch {href}')
    try:
        updated=datetime.fromisoformat(e.findtext('a:updated', '', ns).replace('Z','+00:00'))
        published=e.findtext('a:published', '', ns)
        if updated.tzinfo is None: raise ValueError()
        if published:
            start=datetime.fromisoformat(published.replace('Z','+00:00'))
            if start.tzinfo is None or start>updated: raise ValueError()
            if href.startswith('journal/notes/note-'):
                local=start.astimezone(ZoneInfo('America/New_York'))
                if local.strftime('note-%Y-%m-%d-%H%M.html')!=Path(href).name:
                    errors.append(f'Notebook timestamp differs from filename {href}')
        elif href.startswith('journal/notes/note-'):
            errors.append(f'Missing notebook timestamp {href}')
    except ValueError:
        errors.append(f'Invalid Atom dates or revision order {href}')
if links!=[x['href'] for x in journal]:errors.append('Atom order differs from journal')
if len(set(ids))!=len(ids):errors.append('duplicate Atom IDs')
print(f'{len(pages)} HTML files, {count} local references, {len(archive)} notebook entries, {len(journal)} standalone journal entries')
if errors:
    print('\n'.join(errors));raise SystemExit(1)
print('PASS: local links, fragment IDs, archive ordering, human feed and Atom listing parity')
