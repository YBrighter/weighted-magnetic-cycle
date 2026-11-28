"""Finite candidate-profile checker; not an official universal validator."""
import sys, json, pathlib, hashlib, base64, re
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else '.').resolve()
def sha(b):return hashlib.sha256(b).hexdigest()
def ni(b):return 'ni:///sha-256;'+base64.urlsafe_b64encode(hashlib.sha256(b).digest()).decode().rstrip('=')
def readjson(raw):
 def pairs(p):
  d=dict(p);assert len(d)==len(p),'duplicate decoded key';return d
 def integer(s):
  assert re.fullmatch(r'-?(0|[1-9][0-9]*)',s) and abs(int(s))<=2**53-1;return int(s)
 def bad(s):raise ValueError('non-integer JSON token '+s)
 x=json.loads(raw.decode('utf-8'),object_pairs_hook=pairs,parse_int=integer,parse_float=bad,parse_constant=bad)
 def walk(x):
  if isinstance(x,str):x.encode('utf-8')
  elif isinstance(x,list):
   for v in x:walk(v)
  elif isinstance(x,dict):
   for k,v in x.items():walk(k);walk(v)
 walk(x);return x
raw=(root/'catalog.json').read_bytes(); cat=readjson(raw); disc=readjson((root/'discovery.json').read_bytes());assert any(d['path']=='catalog.json' and d['sha256']==sha(raw) for d in disc['catalogs'])
loc=cat['locators']; data={};done=set();active=set()
for i,e in loc.items():
 p=pathlib.Path(e['path']);assert not p.is_absolute() and '..' not in p.parts
 f=root/p;assert f.is_file() and not f.is_symlink() and f.resolve().is_relative_to(root)
 data[i]=f.read_bytes();assert ni(data[i])==i and e['kind'] in ['bytes','record']
def go(i,kind):
 assert loc[i]['kind']==kind
 if kind=='bytes' or i in done:return
 assert i not in active;active.add(i)
 x=readjson(data[i]);assert set(x)<={'profile','kind','body','requires','extensions'} and x['profile']=='ans-p1/0.1.1' and isinstance(x['body'],dict)
 assert not x.get('extensions') # only this candidate's extension-free record subset
 b=x['body'];requires=x.get('requires',[]);req={q['id']:q['kind'] for q in requires};assert len(req)==len(requires) and all(set(q)=={'id','kind'} for q in requires)
 if x['kind']=='asset':
  assert all(isinstance(b[k],str) and b[k] for k in ['title','scope','content','mediaType']);assert b['source']['locator'] and b['source']['access'] in ['available','limited','restricted','unknown'];assert req[b['content']]=='bytes'
 elif x['kind']=='method':
  assert all(isinstance(b[k],str) and b[k] for k in ['title','scope','skill','input','output']);assert isinstance(b['capabilities'],list) and all(isinstance(v,str) and v for v in b['capabilities']);assert req[b['skill']]=='bytes'
 else:raise ValueError('unsupported kind in this candidate: '+x['kind'])
 for j,k in req.items():go(j,k)
 active.remove(i);done.add(i)
for e in cat['entry']:
 go(e['id'],'record');assert readjson(data[e['id']])['kind']==e['kind']
for i,e in loc.items():go(i,e['kind'])
print('PASS: catalog',sha(raw),'records',len(done),'bytes',len(loc)-len(done),'all declared roles and dependencies locally resolved; no science acceptance')
