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
archive=Path('archive')
knowledge=archive/'knowledge.json'
prior=json.loads(knowledge.read_text()) if knowledge.exists() else []
items={x['url']:x for x in old+prior}
original=set(items)
print('Previous Git entries:',len(prior),'Merged seed:',len(original))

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
feed=[x for x in result if x['source']!='Wikipedia']
if not ok and not items: raise RuntimeError('Keine Quelle erreichbar. Letzte Veröffentlichung bleibt aktiv.')
path.write_text(json.dumps(dict(time=now,ok=ok,total=len(sources),items=wiki+feed),ensure_ascii=False))

# Generate a browser search module from public articles only.
# Only validated lowercase keys and numeric document positions enter the code.
import subprocess
from collections import defaultdict

entries=wiki+feed
assert original.issubset({x['url'] for x in entries}) and len(entries)==len(items)
index=defaultdict(set)
def normalize(word):
    return word.lower().replace('ä','ae').replace('ö','oe').replace('ü','ue').replace('ß','ss')

def keys(text):
    for word in re.findall('[a-zäöüß0-9]+',text.lower()):
        key=normalize(word)
        if not 4<=len(key)<=48: continue
        yield key
        for suffix in ('en','er','es','e','n','s'):
            if key.endswith(suffix) and len(key)-len(suffix)>=5:
                yield key[:-len(suffix)]

for pos,item in enumerate(entries):
    for key in keys(item['title']+' '+item['topic']+' '+item['body']):
        index[key].add(pos)

# Reject frequent stems and empty rules. No source text is evaluated.
rules={k:sorted(v) for k,v in sorted(index.items()) if len(v)<=max(3,len(entries)//3)}
assert rules and all(re.fullmatch('[a-z0-9]{4,48}',k) for k in rules)
lines=['export const version='+str(now)+';', 'export const count='+str(len(rules))+';',
       'function lookup(k){switch(k){']
for key,ids in rules.items():
    lines.append('case '+json.dumps(key)+':return '+json.dumps(ids)+';')
lines.append('default:return []}}')
lines.append('''export function expand(words){
  const ids=new Set();
  for(const word of words){
    const key=word.toLowerCase().replaceAll('ä','ae').replaceAll('ö','oe').replaceAll('ü','ue').replaceAll('ß','ss');
    const variants=[key];
    for(const suffix of ['en','er','es','e','n','s']){
      if(key.endsWith(suffix)&&key.length-suffix.length>=5)variants.push(key.slice(0,-suffix.length));
    }
    for(const v of variants)for(const i of lookup(v))ids.add(i);
  }
  return ids;
}''')
module=Path('site/suche.mjs')
module.write_text('\n'.join(lines))
# Exercise the generated module before GitHub Pages can publish it.
checks='''import {count,expand,version} from './site/suche.mjs';
import assert from 'node:assert/strict';
import fs from 'node:fs';
const rules=JSON.parse(fs.readFileSync(0,'utf8'));
const data=JSON.parse(fs.readFileSync('site/wissen.json','utf8'));
assert.equal(data.time,version);
assert.equal(count,Object.keys(rules).length);
assert.equal(expand([]).size,0);
assert.equal(expand(['<script>']).size,0);
for(const [word,ids] of Object.entries(rules)){
  const hits=expand([word.toUpperCase()]);
  for(const i of ids)assert(hits.has(i)&&data.items[i]);
  if(word.length>=5)assert(expand([word+'en']).has(ids[0]));
}
console.log(count,'Suchregeln getestet');'''
subprocess.run(['node','--input-type=module','-e',checks],input=json.dumps(rules),text=True,check=True,timeout=30)


# Version only the public data built on the runner. Never ingest browser data.
if archive.is_dir():
    from collections import Counter
    def save(name,value):
        target=archive/(name+'.json')
        text=json.dumps(value,ensure_ascii=False,sort_keys=True,indent=1)+'\n'
        assert json.loads(text)==value
        target.write_text(text)
    def load(name,default):
        src=archive/(name+'.json')
        return json.loads(src.read_text()) if src.exists() else default
    memory=load('memory',{})
    links=Counter()
    for x in entries:
        memory.setdefault(x['url'],x['seen'])
        text=x['topic']+' '+x['title']+' '+x['body']
        for sentence in re.split(r'[.!?;\n]+',text.lower()):
            words=[w for w in re.findall('[a-zäöüß][a-zäöüß0-9]{2,39}',sentence) if w not in 'der die das und oder mit sind ist von eine ein den dem des aus für sich als auf durch bei wird einer eines auch nicht werden über nach'.split()]
            pairs=set()
            for j,a in enumerate(words):
                for b in words[j+1:j+5]:
                    if a!=b: pairs.add(' '.join(sorted([a,b])))
            links.update(pairs)
    history=load('learning-log',[])
    history.append(dict(time=now,previous=len(prior),new=len(set(items)-set(x['url'] for x in prior)),total=len(entries),sources=ok,rules=len(rules),connections=len(links)))
    save('knowledge',sorted(entries,key=lambda x:x['url']))
    save('memory',memory)
    save('synapses',dict(links))
    save('skills',{'type':'normalized search keys and article counts','keys':{k:len(v) for k,v in rules.items()}})
    save('learning-log',history)
    print('Verified:',len(original),'previous URLs retained;',len(entries),'total;',len(history),'runs')

# NOVA Wortmodell: smoothed German bigrams. No visitor data on this runner.
from collections import Counter, defaultdict
from math import isclose
unigrams=Counter()
transitions=defaultdict(Counter)
for article in entries:
    for field in ('title','body'):
        for sentence in re.split(r'[.!?;\n]+',article[field].lower()):
            tokens=re.findall(r'[a-zäöüß][a-zäöüß0-9]{1,39}',sentence)
            unigrams.update(tokens)
            for a,b in zip(tokens,tokens[1:]):
                transitions[a][b]+=1
size=sum(unigrams.values())
assert size>0 and transitions
# P(next|word) = (count(word,next) + 3*P(next))/(row_total + 3)
rows={word:[sum(counts.values()),dict(counts)] for word,counts in transitions.items()}
mass=sum(unigrams.values())/size
for word,(total,counts) in rows.items():
    assert all(k in unigrams and n>0 for k,n in counts.items())
    assert isclose((sum(counts.values())+3*mass)/(total+3),1.0)
params=dict(version=1,time=now,size=size,words=dict(unigrams),rows=rows)
model_path=Path('site/nova-model.json')
model_path.write_text(json.dumps(params,ensure_ascii=False,separators=(',',':')))
assert json.loads(model_path.read_text())==params
print('NOVA:',size,'tokens,',len(unigrams),'words,',sum(len(row[1]) for row in rows.values()),'bigrams')
