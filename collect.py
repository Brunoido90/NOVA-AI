import json, html, re, time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlsplit, quote
from xml.etree import ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from email.utils import parsedate_to_datetime

sources = [
 ('Allgemeinwissen','Wikipedia','Erde|Geschichte|Geographie|Kultur|Ozean|Klima'),
 ('Forschung','Wikipedia','Wissenschaft|Forschung|Biologie|Chemie|Genetik'),
 ('Elektronik','Wikipedia','Elektronik|Transistor|Mikrocontroller|Elektrotechnik|Halbleiter|ESP32'),
 ('Informatik','Wikipedia','Programmierung|Informatik|Rust_(Programmiersprache)|WebAssembly|Algorithmus'),
 ('KI','Wikipedia','Künstliche_Intelligenz|Maschinelles_Lernen|Deep_Learning|Künstliches_neuronales_Netz'),
 ('Nachrichten','tagesschau','https://www.tagesschau.de/infoservices/alle-meldungen-100~rss2.xml'),
 ('Raumfahrt','NASA','https://www.nasa.gov/feed/'),
 ('Raumfahrt','Wikipedia','Raumfahrt|Sonnensystem|Raumstation|Technik'),
 ('Mathematik & Physik','Wikipedia','Mathematik|Physik|Quantenmechanik|Algebra|Relativitätstheorie'),
 ('Sprachen','Wikipedia','Sprache|Linguistik|Grammatik|Mehrsprachigkeit|Phonetik'),
 ('Informatik','heise','https://www.heise.de/rss/heise-atom.xml'),
 ('Nachrichten','ZDF','https://www.zdf.de/rss/zdf/nachrichten')]
now=int(time.time())
path=Path('site/wissen.json')
old=json.loads(path.read_text())['items'] if path.exists() else []
items={x['url']:x for x in old if now-x['seen']<30*86400}

def get(url):
    req=Request(url,headers={'User-Agent':'NOVA-AI/2.0 (https://github.com/Brunoido90/NOVA-AI)'})
    with urlopen(req,timeout=12) as response:
        return response.read(3000000)

def read(src):
    topic,name,url=src
    try:
        if name=='Wikipedia':
            titles=url.split('|')
            title=titles[(now//21600)%len(titles)]
            data=json.loads(get('https://de.wikipedia.org/api/rest_v1/page/summary/'+quote(title)))
            link=data['content_urls']['desktop']['page']
            return [(data['title'],link,data['extract'][:600],0)]
        root=ET.fromstring(get(url))
        out=[]
        for entry in (root.findall('.//item') or root.findall('{*}entry'))[:12]:
            link=entry.find('{*}link')
            if link is None: continue
            href=link.get('href') or link.text or ''
            title=entry.findtext('{*}title','')
            try: date=int(parsedate_to_datetime(entry.findtext('{*}pubDate')).timestamp())
            except Exception: date=0
            out.append((title,href,'',date))
        return out
    except Exception as e:
        print(name,topic,type(e).__name__)
        return []

ok=[]
with ThreadPoolExecutor(3) as pool:
    for (topic,name,_),rows in zip(sources,pool.map(read,sources)):
        count=0
        for title,link,body,date in rows:
            if not re.match(r'^https://[a-zA-Z0-9.-]+/',link) or not title: continue
            items[link]=dict(topic=topic,source=name,url=link,title=html.unescape(title)[:200],body=body,seen=now,date=date)
            count+=1
        if count: ok.append(name+' · '+topic)
        print(topic,name,count)
result=sorted(items.values(),key=lambda x:(x['seen'],x['date']),reverse=True)
wiki=[x for x in result if x['source']=='Wikipedia']
feed=[x for x in result if x['source']!='Wikipedia'][:280]
if not ok: raise RuntimeError('Keine Quelle erreichbar. Letzte Veröffentlichung bleibt aktiv.')
path.write_text(json.dumps(dict(time=now,ok=ok,total=len(sources),items=wiki+feed),ensure_ascii=False))
