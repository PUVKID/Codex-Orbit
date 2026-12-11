"""Publish reviewed changes in allocated daily slots; no AI calls or empty commits."""
from __future__ import annotations
import argparse,base64,datetime as dt,hashlib,json,os,re,subprocess,urllib.request
from pathlib import Path,PurePosixPath

KST=dt.timezone(dt.timedelta(hours=9))
def sha(d):return hashlib.sha256(d).hexdigest()
def git(*args,input=None):return subprocess.check_output(['git',*args],input=input)
def safe_path(value):
 p=PurePosixPath(value)
 if not value or p.is_absolute() or '..'in p.parts or '\\'in value or ':'in value or value!=p.as_posix() or any(x.lower()=='.git'for x in p.parts):raise ValueError('Unsafe publication path')
 control=value.casefold()
 if control.startswith('.github/') or control.startswith('scripts/queued_publication') or control.startswith('scripts/queued_release') or control.startswith('tests/test_queue'):raise ValueError('Payload cannot replace publication controls')
 return p
# A verified presentation prefix sits outside the reviewed source bytes.
READER_HEADERS = {
 "README.en.md": "6349025a18782ca2029b1ae42393bf3c5c64d1de53660c0c4221ff80aebe7d76",
 "README.md": "d3cfa4a299c822295b45dc7e58002eaf52311cd4a9ba95df08c9b43261f07f86",
 "docs/REVISION_INDEX.md": "1c7f3e59655b693252631f8123cae7e3ce926c1ce9588a13f681550d7f705caa",
 "docs/읽기안내/레벨1.md": "2cae44dc6ed51de8be0b6776163c0cb7ed525e3e124f793eb3b1dd3fad19eabe",
 "docs/읽기안내/레벨2.md": "4710689b753f5bb80050ced1e5ad3e34e92d1691b522aaf516b8d90591278513",
 "docs/읽기안내/레벨3.md": "803200a75d3831c29241ee1f8c2ae3072fc1bfcb2414e443686cdee49623bae2",
 "docs/읽기안내/레벨4.md": "e4ca566b0de1725e9e86b2a865399cb7d54d2d57bff5e36c08d69e66a2d263bc",
 "docs/읽기안내/레벨5.md": "a0fb2e60d7beb7b6a4fd893a96022efa0b328d80a748bd70ad4da222fddffcc5",
 "en/README.md": "dc84a8933973550262ebd9bd8bccb21075091a46b1692297681d6aaf886a394a",
 "en/docs/levels/level1.md": "7afa2d650086fdce157b307325787590f19b8f83fdce334a3969c3a771bbf68f",
 "en/docs/levels/level2.md": "d5fd8a3da66dd96813d809a5df64741dffdbeeb1134b97d89ff1911b14241dfa",
 "en/docs/levels/level3.md": "20c48b2f22f887f3af91b1790dfc13507bac9c852559aeae616d3e485b114e09",
 "en/docs/levels/level4.md": "83f8a17f327f3933742e64c99d2bba761d0a0247ba0e6f799f9963f72cc1a1db",
 "en/docs/levels/level5.md": "98bad0e48667ee5c09436ebc32a20998e86cce5bc28220355293f0f13e7fe7b0"
}
def document_parts(name, data):
 if data is None or name not in READER_HEADERS:
  return b'', data
 marker = b'<!-- ky-reader:end -->\n\n'
 head, found, body = data.partition(marker)
 if found and sha(head + marker) == READER_HEADERS[name]:
  return head + marker, body
 return b'', data
def plan_files(root,payload):
 result=[];seen=set();total=0
 version=payload.get('schema_version',1)
 if version not in [1,2]:raise ValueError('Unsupported payload schema')
 file_limit=10000 if version==2 else 1000
 byte_limit=(32 if version==2 else 5)*1024**2
 if not 0<len(payload['files'])<=file_limit:raise ValueError('Invalid payload file count')
 for row in payload['files']:
  name=row['path'];p=safe_path(name)
  if name in seen:raise ValueError('Duplicate payload path')
  seen.add(name);target=root.joinpath(*p.parts)
  if target.is_symlink() or any(x.is_symlink()for x in target.parents if x!=root.parent):raise ValueError('Symlink publication target')
  if not target.resolve().is_relative_to(root.resolve()):raise ValueError('Publication escaped repository')
  d=base64.b64decode(row['content_base64'],validate=True);total+=len(d)
  if len(d)>byte_limit or total>50*1024**2 or sha(d)!=row['sha256']:raise ValueError('Payload bytes mismatch or too large')
  header,body=document_parts(name,target.read_bytes() if target.is_file() else None)
  current=sha(body) if body is not None else None
  if current==row['sha256']:continue
  if current!=row['before_sha256']:raise ValueError('Concurrent change: '+name)
  result.append((target,header+d))
 return result
def due_entries(config,calendar,state,now):
 if not re.fullmatch(r'PUVKID/[A-Za-z0-9_.-]+',config['repository']):raise ValueError('Unapproved repository')
 if not isinstance(calendar['daily_limit'],int) or not 1<=calendar['daily_limit']<=10000:raise ValueError('Invalid observed daily target')
 ids=set();slots=set();lookup={}
 for x in calendar['entries']:
  key=(x['date'],x['slot'])
  if x['id']in ids or key in slots or not 1<=x['slot']<=calendar['daily_limit']:raise ValueError('Duplicate allocation or invalid slot')
  ids.add(x['id']);slots.add(key);lookup[x['id']]=x
 due=[]
 for x in config['entries']:
  if x['id']in state.get('published',{}):continue
  alloc=lookup.get(x['id'])
  if not alloc or alloc['repository']!=config['repository']or alloc['date']!=x['date']:raise ValueError('Allocation missing or changed')
  when=dt.datetime.fromisoformat(x['not_before'])
  if when.tzinfo is None or when.astimezone(KST).date().isoformat()!=x['date']:raise ValueError('Invalid date/time')
  today=now.astimezone(KST).date().isoformat()
  if x['date']<today:raise ValueError('Expired queue item needs a new daily slot: '+x['id'])
  if now>=when:due.append(x)
 return sorted(due,key=lambda x:lookup[x['id']]['slot'])[:calendar['daily_limit']]
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--apply',action='store_true');args=parser.parse_args()
 root=Path.cwd().resolve();config=json.loads((root/'.github/publication-queue.json').read_bytes());statepath=root/'.github/publication-state.json';state=json.loads(statepath.read_bytes())if statepath.exists()else {'published':{}}
 req=urllib.request.Request('https://raw.githubusercontent.com/PUVKID/PUVKID/main/.github/publication-calendar.json',headers={'User-Agent':'PUVKID-reviewed-publication'})
 with urllib.request.urlopen(req,timeout=30)as r:calendar=json.load(r)
 now=dt.datetime.now(dt.timezone.utc);entries=due_entries(config,calendar,state,now)
 if not entries:print('No due reviewed changes; no commit.');return
 if os.environ.get('GITHUB_REPOSITORY')!=config['repository']:raise ValueError('Repository mismatch')
 if git('status','--porcelain=v1','-z'):raise ValueError('Checkout must be clean')
 for entry in entries:
  if not re.fullmatch('[0-9a-f]{40}',entry['payload_commit']):raise ValueError('Invalid immutable payload commit')
  git('fetch','--no-tags','origin',entry['payload_commit']);raw=git('show',entry['payload_commit']+':bundle.json')
  if sha(raw)!=entry['payload_sha256']:raise ValueError('Pinned payload mismatch')
  payload=json.loads(raw)
  if payload['id']!=entry['id']or payload['repository']!=config['repository']or not re.fullmatch('[0-9a-f]{64}',payload['independent_review_sha256']):raise ValueError('Reviewed payload mismatch')
  plan=plan_files(root,payload)
  if not plan:print('Changes already present; no empty or state-only commit:',entry['id']);continue
  if not args.apply:print('Validated due item without publishing:',entry['id'],len(plan));continue
  head=git('rev-parse','HEAD').decode().strip();remote=git('ls-remote','origin','refs/heads/main').decode().split()[0]
  if head!=remote:raise ValueError('Default branch changed before publication')
  for path,data in plan:path.parent.mkdir(parents=True,exist_ok=True);path.write_bytes(data)
  state['published'][entry['id']]={'published_at':now.isoformat(),'allocated_date':entry['date'],'payload_commit':entry['payload_commit'],'files':len(plan),'source_parent':head}
  statepath.write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n',encoding='utf-8');paths=[str(p.relative_to(root))for p,d in plan]+['.github/publication-state.json'];git('add','--',*paths)
  if subprocess.run(['git','diff','--cached','--quiet']).returncode==0:raise ValueError('Refusing empty commit')
  git('-c','user.name=Kwak Yunsuk','-c','user.email=lukeyun@kyonggi.ac.kr','commit','-m',payload['message']);git('push','origin','HEAD:refs/heads/main')
  print('Published real reviewed changes:',entry['id'],len(plan))
if __name__=='__main__':main()
