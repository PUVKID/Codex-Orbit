"""Publish only the verified draft after all scheduled source packages are recorded."""
from pathlib import Path
import os,json,datetime as dt,urllib.request,urllib.error,subprocess,argparse

def ready(config,queue,state,now):
 if config['repository']!='PUVKID/Codex-Orbit' or config['tag_name']!='v4.9.1':raise ValueError('Unapproved release')
 when=dt.datetime.fromisoformat(config['not_before'])
 if when.tzinfo is None:raise ValueError('Timezone required')
 if now<when:return False
 lookup={x['id']:x for x in queue['entries']}
 if len(config['required_ids'])!=5 or len(set(config['required_ids']))!=5:raise ValueError('Five distinct packages required')
 for name in config['required_ids']:
  p=state.get('published',{}).get(name);q=lookup.get(name)
  if not p:return False
  if not q or p['payload_commit']!=q['payload_commit']:raise ValueError('Source package mismatch')
 return True

def check_assets(config,assets):
 expected={x['name']:x for x in config['assets']}
 if len(config['assets'])!=2 or set(expected)!={'CodexOrbit.exe','CodexOrbit-Setup.exe'} or len(assets)!=2 or {a.get('name')for a in assets}!=set(expected):raise ValueError('Exact release artifacts required')
 for asset in assets:
  x=expected.get(asset['name'])
  if not x or asset['size']!=x['bytes'] or asset.get('digest')!='sha256:'+x['sha256'] or asset.get('state')!='uploaded':raise ValueError('Draft artifact identity mismatch')

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');args=ap.parse_args();root=Path.cwd()
 config=json.loads((root/'.github/queued-release.json').read_bytes());queue=json.loads((root/'.github/publication-queue.json').read_bytes());sp=root/'.github/publication-state.json';state=json.loads(sp.read_bytes())if sp.exists()else{'published':{}}
 if not ready(config,queue,state,dt.datetime.now(dt.timezone.utc)):print('Release waits for reviewed source packages; no mutation.');return
 if os.environ.get('GITHUB_REPOSITORY')!=config['repository']:raise ValueError('Repository mismatch')
 token=os.environ.get('GITHUB_TOKEN')
 if not token:raise ValueError('Workflow token required')
 def api(path,method='GET',data=None):
  if not path.startswith('/repos/PUVKID/Codex-Orbit/'):raise ValueError('Unapproved endpoint')
  req=urllib.request.Request('https://api.github.com'+path,data=json.dumps(data).encode()if data is not None else None,headers={'User-Agent':'PUVKID-verified-queued-release','Authorization':'Bearer '+token,'Accept':'application/vnd.github+json','Content-Type':'application/json'},method=method)
  with urllib.request.urlopen(req,timeout=30)as r:return json.load(r)
 release=api('/repos/PUVKID/Codex-Orbit/releases/'+str(config['release_id']))
 if release['tag_name']!=config['tag_name'] or release['prerelease']:raise ValueError('Draft release mismatch')
 check_assets(config,api('/repos/PUVKID/Codex-Orbit/releases/'+str(config['release_id'])+'/assets'))
 if release['draft']is False:print('Verified release already published; no repeated mutation.');return
 head=subprocess.check_output(['git','rev-parse','HEAD']).decode().strip()
 if api('/repos/PUVKID/Codex-Orbit/git/ref/heads/main')['object']['sha']!=head:raise ValueError('Main advanced; retry with a fresh checkout')
 try:
  tag=api('/repos/PUVKID/Codex-Orbit/git/ref/tags/'+config['tag_name'])
  if tag['object']['type']!='commit' or tag['object']['sha']!=head:raise ValueError('Existing release tag differs')
 except urllib.error.HTTPError as e:
  if e.code!=404:raise
 if not args.apply:print('Draft and source identity validated; dry run only.');return
 result=api('/repos/PUVKID/Codex-Orbit/releases/'+str(config['release_id']),'PATCH',{'draft':False,'target_commitish':head})
 if result['draft']is not False:raise ValueError('Release publication not confirmed')
 print('Published verified release:',result['html_url'])

def followups_main():
 from queued_release_followups import run
 root=Path.cwd()
 config=root/'.github/queued-release-followups.json'
 if not config.is_file():
  return
 queue=json.loads((root/'.github/publication-queue.json').read_bytes())
 path=root/'.github/publication-state.json'
 state=json.loads(path.read_bytes()) if path.is_file() else {'published':{}}
 token=os.environ.get('GITHUB_TOKEN')
 if os.environ.get('GITHUB_REPOSITORY')!='PUVKID/Codex-Orbit' or not token:
  raise ValueError('Authenticated Orbit release workflow required')
 def api(path,method='GET',data=None):
  if not path.startswith('/repos/PUVKID/Codex-Orbit/'):
   raise ValueError('Unapproved endpoint')
  body=json.dumps(data).encode() if data is not None else None
  headers={'Authorization':'Bearer '+token,'User-Agent':'PUVKID-reviewed-releases','Accept':'application/vnd.github+json','Content-Type':'application/json'}
  req=urllib.request.Request('https://api.github.com'+path,data=body,headers=headers,method=method)
  with urllib.request.urlopen(req,timeout=30) as response:
   return json.load(response)
 run(json.loads(config.read_bytes()),queue,state,dt.datetime.now(dt.timezone.utc),api,check_assets,'--apply' in __import__('sys').argv)

if __name__=='__main__':
 main()
 followups_main()

