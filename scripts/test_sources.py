r"""Test whether news sources can be read: front page, then the first three articles found on it.

Usage:
    python test_sources.py <list.txt>

Each line of the list: name|front page|regular expression that matches its article links, such as
    npr|https://www.npr.org/sections/world/|npr\.org/2026/
Needs `obscura` on the PATH. About 7 sources take half a minute; for more, run two lists at once.
Prints the length, a possible paywall or bot check, and a line from the middle of each article. It
only helps to look: read that line, since "WALL?" can be a harmless notice, a few hundred characters
are not an article, and no links may mean that the front page needs another address.
"""
import re,subprocess,sys
from concurrent.futures import ThreadPoolExecutor as P
sys.stdout.reconfigure(encoding='utf-8')
WALL=re.compile(r'subscribe to (?:read|continue|unlock)|to continue reading|sign in to read|create (?:a|your) free account|already a subscriber|verify you are human|articles? (?:remaining|left)|just a moment|access denied|enable javascript|付费|訂閱後|登录后',re.I)
def ob(u,d):
    try: return subprocess.run(['obscura','fetch',u,'--dump',d],capture_output=True,timeout=40).stdout.decode('utf-8','replace')
    except subprocess.TimeoutExpired: return ''
def one(line):
    n,u,rx=line.strip().split('|',2); raw=ob(u,'links'); L=[]
    for x in raw.splitlines():
        a=x.split('\t')[0].split(' ')[0].split('#')[0].split('?')[0]
        if re.search(rx,a) and a not in L: L.append(a)
    out=[f'### {n}: {len(raw.splitlines())} links, {len(L)} articles']
    if not L: out.append('   sample: '+' '.join(x.split()[0] for x in raw.splitlines()[20:28] if x.split())[:600])
    with P(3) as p:
        for a,t in zip(L[:3],p.map(lambda a:ob(a,'text'),L[:3])):
            t=re.sub(r'\s+',' ',t); w=WALL.search(t); out.append(f'  {len(t)} chars {"WALL? "+t[max(0,w.start()-50):w.end()+50] if w else "ok"} | {a[-95:]}\n      mid: {t[len(t)//2:len(t)//2+110]}')
    return '\n'.join(out)
with P(7) as p:
    for r in p.map(one,[l for l in open(sys.argv[1],encoding='utf-8') if l.strip()]): print(r,flush=True)
