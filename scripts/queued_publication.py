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
 "README.en.md": "dd4349903fe5fa99da3df9ad976a36a53174990b20426cfd6bf5ef6c1004ec92",
 "README.md": "06fd4b3cc07cdb9825211848c28c7dfc6d2eb92f0dcdf4bdc23c962208194809",
 "docs/REVISION_INDEX.md": "8b47949d19d607721e62d1a1abd2efeb00bb2375197396c720eac3b4f48de224",
 "docs/읽기안내/레벨1.md": "5d9734c18b51954e4e1be3771fb343b03f58d37d5681988b0b0c57d870cdb221",
 "docs/읽기안내/레벨2.md": "ca77075f379837566e79c98f4b068f778b197623c8802974fd4f2b348ddd1f99",
 "docs/읽기안내/레벨3.md": "f4f206a2a008fd961f6d3df66aef063eb95b26619438eddbbc506232d91a903a",
 "docs/읽기안내/레벨4.md": "10484ccad970c6d059208e8e53b988b803da447d7cccf384e6ee78af3c3cc376",
 "docs/읽기안내/레벨5.md": "2dac6cbad8fcfcc72094c29382c2fa274f896ce43bdd0c0f306e4deef68c5e0e",
 "en/README.md": "19d76facaf69b73a68f5c5d370d3741abfdb8a6efc3703d721cab4111ed8063c",
 "en/docs/levels/level1.md": "ad836d65648971df3db158e8039f9fe491e0fe109b0bf497cfea313dac369fb7",
 "en/docs/levels/level2.md": "793a819124de79631f20e25f2802271cc42da063ce10a9dcea76837fb68a253c",
 "en/docs/levels/level3.md": "79cb1b12256f03a8f621522121920cd2b09f4d37c96539109d7fd1eb9d1eb968",
 "en/docs/levels/level4.md": "237d51aedca183952afda13d47d78865617aadaa63892a47fc9854cc5214f2dc",
 "en/docs/levels/level5.md": "f20f7a8828663569b15db5ff90e611d93c95767abffe35c40181b79ee2220cc8"
}
def document_parts(name, data):
 if data is None or name not in READER_HEADERS:
  return b'', data
 marker = b'<!-- ky-reader:end -->\n\n'
 head, found, body = data.partition(marker)
 if found and sha(head + marker) == READER_HEADERS[name]:
  return head + marker, body
 return b'', data
"""Format the prose around code blocks without editing the code or link targets."""
import posixpath
import re
from urllib.parse import quote

def _label(value):
    return re.sub(r'\s+', ' ',re.sub(r'<[^>]*>|[*_\x60]','',re.sub(r'!?\[([^]]*)\]\([^)]*\)',r'\1',value))).strip()

def _cells(line):
    if not line.startswith('|') or not line.rstrip().endswith('|'):
        return []
    return [c.strip() for c in re.split(r'(?<!\\)\|',line.rstrip()[1:-1])]

def _column(header, cells, first):
    vals=[_label(c) for c in cells if c.strip() not in ('','–','—','-')]
    if not vals:return ':---'
    if re.fullmatch(r'(?i)(차수|단계|구분|레벨|순서|번호|항목 번호|revision|version|round|step|level|index|no\.?|순번|단위|unit|상태|status)',_label(header)) and max(map(len,vals))<=32:
        return ':---:'
    if sum(bool(re.fullmatch(r'[+\-−~<>≈≥≤]?\s*[\d.,]+(?:\s*(?:±|~|–|/|×)\s*[\d.,]+)?\s*(?:%|개|건|회|장|행|s|ms|px|초|MB|KB|GB|GiB|°C)?',v)) for v in vals)>=len(vals)*.75:
        return '---:'
    if max(map(len,vals))<=12 and (first or any('](' in c for c in cells)):
        return ':---:'
    return ':---'

def _table(rows):
    columns=list(zip(*rows))
    aligns=[_column(col[0],col[2:],i==0) for i,col in enumerate(columns)]
    result=[]
    for i,row in enumerate(rows):
        if i==1:row=aligns
        if i>=2:
            row=list(row)
            x=row[0]
            if 0<len(_label(x))<=45 and not any(ch in x for ch in ('*','<','>','\x60','![')) and aligns[0]!='---:':
                row[0]='**'+x+'**'
            for j,c in enumerate(row):
                if len(c)>100 and not re.search(r'[\[\]<>\x60*]|https?://',c):
                    row[j]=re.sub(r'(?<=[.!?。]) +(?=[가-힣A-Z])','<br>',c,count=1)
        result.append('| '+' | '.join(row)+' |')
    return result

def _html_table(match):
    table=match.group()
    if '<table' in table[7:] or 'rowspan=' in table or 'colspan=' in table:return table
    def tr(m):
        count=0
        def cell(c):
            nonlocal count
            count+=1
            tag,attrs,text=c.groups()
            attrs=re.sub(r'\s+align=(["\x27])\w+\1','',attrs)
            if tag=='th':align='center'
            elif count==1 and len(_label(text))<48:
                align='center'
                if '<strong' not in text and '<img' not in text and text.strip():text='<strong>'+text+'</strong>'
            elif re.fullmatch(r'\d+([.,]\d+)?%?',_label(text)):align='right'
            else:
                align='left'
                if '<br>' in text and '<strong' not in text and '<a ' not in text and len(text.split('<br>')[0])<34:
                    a,b=text.split('<br>',1);text='<strong>'+a+'</strong><br>'+b
            return '<'+tag+attrs+' align="'+align+'">'+text+'</'+tag+'>'
        return re.sub(r'<(td|th)([^>]*)>(.*?)</\1>',cell,m.group(),flags=re.S)
    return re.sub(r'<tr\b[^>]*>.*?</tr>',tr,table,flags=re.S)

def _prose(line,lead):
    if not line or len(line)>4800 or not re.match(r'^[가-힣A-Za-z0-9“‘]',line) or re.search(r'[<>\[\]\x60\\]|https?://|  $',line):
        return line
    sentences=re.split(r'(?<=[.!?。]) +(?=[가-힣A-Z“‘])',line)
    if len(sentences)==1:return line
    if lead and 15<=len(sentences[0])<=145 and '*' not in sentences[0] and not re.search(r'\b(?:e\.g|i\.e|Fig|Mr|Dr)\.$',sentences[0]):
        sentences[0]='**'+sentences[0]+'**'
    if len(line)<105 and not lead:return line
    parts=[sentences[0]]
    for sent in sentences[1:]:
        if len(parts[-1])>88 or (lead and len(parts)==1) or len(parts[-1])+len(sent)>170:parts.append(sent)
        else:parts[-1]+=' '+sent
    return '\n\n'.join(parts)

def layout_document(name, data):
    src=data.decode('utf-8-sig')
    if '<!-- ky-reader:end -->' in src:
        front,body=src.split('<!-- ky-reader:end -->',1)
        return (front+'<!-- ky-reader:end -->\n\n').encode()+layout_document(name,body.lstrip('\r\n').encode())
    src=re.sub(r'<!-- language-choice:start -->([\s\S]*?)<!-- language-choice:end -->',lambda m:m[1] if '|' in m[1] else m[0],src)
    lines=src.split('\n');out=[];i=0;lead=True;section=0
    art=quote(posixpath.relpath('assets/ky/section.svg',posixpath.dirname(name) or '.'),safe='/.-_')
    while i<len(lines):
        line=lines[i];s=line.strip()
        fence=re.match(r'^\s*(\x60{3,}|~{3,})',line)
        if fence:
            mark=fence[1];end=i+1
            while end<len(lines) and not re.fullmatch(re.escape(mark[0])+'{'+str(len(mark))+r',}\s*',lines[end].lstrip()):end+=1
            out.extend(lines[i:end+1]);i=end+1;continue
        if s.startswith(('<!--','<pre','<code','<script','<style','<svg')):
            stop='-->' if s.startswith('<!--') else '</'+re.match(r'<(\w+)',s)[1]+'>'
            while i<len(lines):
                out.append(lines[i]);i+=1
                if stop in lines[i-1]:break
            continue
        if s.startswith('<table'):
            end=i
            while end<len(lines) and '</table>' not in lines[end]:end+=1
            block='\n'.join(lines[i:end+1])
            out.append(re.sub(r'<table\b.*?</table>',_html_table,block,flags=re.S));i=end+1;continue
        if line.startswith('|') and i+1<len(lines):
            head=_cells(line);sep=_cells(lines[i+1])
            if head and len(head)==len(sep) and all(re.fullmatch(r':?-+:?',x) for x in sep):
                rows=[head,sep];end=i+2
                while end<len(lines) and lines[end].startswith('|'):
                    r=_cells(lines[end])
                    if len(r)!=len(head):break
                    rows.append(r);end+=1
                if len(rows)>2 and (end==len(lines) or not lines[end].startswith('|')):
                    if out and out[-1].strip():out.append('')
                    out.extend(_table(rows));i=end
                    if end<len(lines) and lines[end].strip():out.append('')
                    lead=False;continue
        if line.startswith('## '):
            section+=1;lead=True
            if out and out[-1].strip():out.append('')
            out.extend(['<img src="'+art+'" width="46" height="5" alt=""/>','',line])
            if i+1<len(lines) and lines[i+1].strip():out.append('')
        elif line.startswith(('# ','### ','#### ')):
            lead=True
            if out and out[-1].strip():out.append('')
            out.append(line)
            if i+1<len(lines) and lines[i+1].strip():out.append('')
        elif re.fullmatch(r'<summary>[^<>]+</summary>',s):
            out.append(line.replace('<summary>','<summary><strong>').replace('</summary>','</strong></summary>'))
        elif re.fullmatch(r'!\[[^\]]*\]\([^)]+\)',line):
            out.extend(['<div align="center">','',line,'','</div>',''])
        elif re.match(r'^(?:[-*] |\d+\. )[^:\[\]\x60*<>]{2,26}: ',line):
            out.append(re.sub(r'^([-*] |\d+\. )([^:]+): ',r'\1**\2**: ',line))
        elif i==0 or not lines[i-1].strip():
            out.append(_prose(line,lead))
            if re.match(r'^[가-힣A-Za-z0-9*]',s):lead=False
        else:out.append(line)
        i+=1
    if not section:
        for j,x in enumerate(out):
            if x.startswith('# '):
                out[j+1:j+1]=['','<img src="'+art+'" width="46" height="5" alt=""/>',''];break
    if len(out)>4 and re.fullmatch(r'# (?:전체 비교|전체 변경 비교|Full comparison) · [\d /]+',out[0].strip()) and re.search(r'(?m)^\x60{3,}diff\s*$',src):
        added=sum(l.startswith('+') and not l.startswith('+++ ') for l in lines)
        removed=sum(l.startswith('-') and not l.startswith('--- ') for l in lines)
        chunks=sum(l.startswith('@@ ') for l in lines)
        english=name.startswith('en/')
        labels='| Added lines | Removed lines | Diff hunks |' if english else '| 추가된 줄 | 삭제된 줄 | 변경 구간 |'
        out[4:4]=[labels,'| ---: | ---: | ---: |',f'| **+{added:,}** | **−{removed:,}** | {chunks:,} |','']
    return '\n'.join(out).encode('utf8')


# Only exact reviewed pairs are valid for the transition between editions.
READER_EDITIONS = {
 "README.en.md": {
  "171eb5896541933ca60dfc9fe0be2aa969d6e449d216b8f6a85c6fe5975e6bfb": "a50612ffb6796a997e4a010446c86856ddd8d68260427bed1b3306148a06926a",
  "1e9c76f587183d3076c0799498c4be68aeebc801d0a4d7d3e426c3fa43d3c244": "ff0d26a0159b008808e99ee156afc1369ade883db23beaef4cc2ef1de45b6ced",
  "243ba934d783a36b2d4275fc6938f5a82b00ee88fa72e37939ba194bdf523b78": "45229c8f23a1a8face85c3dc0a10f01245b6ab72b37af0c39f51b85ff3370606",
  "2efc86399849aef2b24252536f37ded5bb917477209009802d410fbbfc87d431": "94795edf2e0a172d4d6015106011e71894090c5acb53a39a8d96eee6fd5bdfe0",
  "8580b06e774ae80073de087b986fab84cda6cbd099932a546532c0c44c6a64c2": "e00d93292cdfa0e94e7348bb3ba72452245f753df9948c5905c6e232029f3f32",
  "d04ad0325496108e34426b6f5eda50fc7b5502d9c759bcc15e346365a9830168": "aa2ee845669b8e05b75a9bbfd69ecfde339533e0b8264fe5c233f12b304eca75",
  "edeec10698e9b34010fb3f2383a3d8869b133466cc54eabd1c1f08d7a29f40b2": "cd8230cbfe263a03f886b81c5641b4d963f1cb898e2f5990f38cf12417ef3439",
  "fccd7a537e16b26d887b271ae237f181a68e776853d3c86469c422d343e92713": "ff0d26a0159b008808e99ee156afc1369ade883db23beaef4cc2ef1de45b6ced"
 },
 "README.md": {
  "10b506e728f52a666cb711418212fd1530e9d6eb2082573b1ade0ba77b1457a6": "4631458a9ef529ddd70d4306aea0303d7e1d8b35e96bb9d770210e28765360ba",
  "1e890a2214fcc7af15aec8f2fd4ec8bc83ccaf4d97af1186517a147faf83b932": "b57d1a93dc2930797e371a2461afc9f89a93900f4d95dfc841494852a40ec3d1",
  "4598a19183b484232771b6108620ec270c97eedb7e785fa7efcd73d5b16f5566": "93c6aa2cfd97ac96e245eb700fd93425cec6eb4106327948767541c087e09a86",
  "4cbeb15b5334c6d86e46553076f7ba219db2ebb3ef4b71dcde9cf1829881b7f6": "1187b8f575a542bdc5641bbf5d469abdda30d69fc6b4ac028ed6fc904ffd9bc2",
  "9c8501c0f88d4318be9bd0297a32e482836be078cd2c95d7698c0f4a06cb0bff": "a462414157323b106595cec4f58c9bfdbcbdf67fcd3fa6614a7f8d8072dae8f1",
  "9d8957b80e9c195ab28ca3bb763cde7026bfaf53776e1ba2f6f1fa763437b626": "83caac2de6a56780d9d61d21812219e42616892569e9a3ec4919a64fa96aa8c4",
  "a0c384c3af7bb6960ad573f73f2a39c43267542cfe470496ef3d429518302ab3": "b57d1a93dc2930797e371a2461afc9f89a93900f4d95dfc841494852a40ec3d1",
  "ef23a8a005a0d322157a34c12ad409053b824f93c74e62141b492ae4f60f0eb5": "1f7eb03e99390352ea8e3b8386eefa091de0776f923661b03070f37de6fbeec7"
 },
 "docs/REVISION_INDEX.md": {
  "040827c4c6186623bbe07ba070ec0072e8e9c5ba48057174e5e04f5f1d9c554b": "805e4376185134cd521219c3c77c4abb1f888ba33184bb9654981de66a0560f9",
  "0ddd56980ab05fd1ee8ac7555a769d69ce7c4bc974849bb6a9b450f89b1893b4": "805e4376185134cd521219c3c77c4abb1f888ba33184bb9654981de66a0560f9",
  "7cfff3b8adcba31b54943cd2ed0765cad4afa9e90f1a815239f0d424fe7afb29": "5cb6ab8f40f7d95ed1219b2460078a179dabfa72c37975fc37404c11c4df880b",
  "abe8b8c42b9108d30a944d7b95626064da101c121c79748d3b503ae127a9eba6": "6a1ff76b2f9bd05ddafe4bfdc82d02471e431db53a9d6b04f894f21bb8a0254d",
  "b102c224ba50f9209f19cf5172874b9de2bd22d9abbd50b96351d255f162391a": "8822887e8df1e79cbcd673292beb75f6e2aa770fe245cc6cc9d9a8b5fd13fea6",
  "d17411a7a68088f9cf4de37c67553eea26807e9d85f32c06131ee9bfd4348949": "f95c28b2e18db7c3a6cc51d4f5667e915ddabe92a0efc28e36b7ca6b3e5c00f3",
  "db8939b3ca88940a121c156caa9872d6bc74bca4117591b0e8aa194f644cb76b": "7af18a4fdce8c06ac4f69ec3dd80cd2a6e40fda0f519e170f9c9b9a28a357db0",
  "e951cb2eb36a06425c42eb6a4fd7ea5cedb6d1e9175a9ccedad2664e7ef986d9": "87b16754060a989482b70d25e83ce958ae3732ab5481913744b41fdb7fd11466"
 },
 "docs/읽기안내/레벨1.md": {
  "27e77a386baac78e345756cb2960087895c795d19ffb9c88dac9a8bdf77e855e": "b6be1f12c9013225992d8d903d7bd485ba94df9b70230724d4d1db19a42d5c01",
  "70febffeb5a52688ee626c6ad9ad35711e623e1177bacc2b5e5bdfb5771105de": "b6be1f12c9013225992d8d903d7bd485ba94df9b70230724d4d1db19a42d5c01",
  "951df4e613b1aeffb86130605634271dca09947116008eedfa2500321a977b07": "5df32c0f3230e861af235cacb4e35c38cb82c3bc2eacb0e265471c08fdaa813f",
  "c86583d138edd49774ea45e6fc9ef8c464120023456272e8fdf499372c9866de": "a3e00d10d5d7613a2e27b1351665b77ed978e1e2be39e45ae1cb0227fde0eadc"
 },
 "docs/읽기안내/레벨2.md": {
  "10c77b4f985517276944ead5c434e64f0b0a79cc90292ec841eb41262e8b08ab": "1b16f52f3591be974f9093f237b0e5cd9265945d1014376450258f8a561c7853",
  "5780b6ec19129b9d65499689c4383a696a727e83a0584d10c6f0c422ac0ba41f": "1b16f52f3591be974f9093f237b0e5cd9265945d1014376450258f8a561c7853",
  "bb2bd7cac6ee25ca01a1931cd051a26efaff563bf39aa8c3f9d7145844d9c3b1": "7f30fcccabc5fbd9f805941d144bb2fbdf7e0bd406162bd444be0b10ea497595",
  "d6832113823820fabed7e6e4af582e9b9f45706d939475272d93d2e1b36b1c1a": "b1f84dee6a973584484120b01ad5625dbf892c3a208e4fecbac0d4f659d2a186"
 },
 "docs/읽기안내/레벨3.md": {
  "48f3f7220b918431417dbb7801412fbfae5cf9fd083d1976d2307b58bca73cfb": "a0c1fbc14a06a25bd8b2336a0d7a2e999fe2940dca78bfcffeeea5195325c77e",
  "97f524792dcb49ea98f42f18b690d512f22ade7ea2b6726e98283283a143d395": "740552e9f4778d593e8d2e553e1f33da3e8aa19c864725998fd01cf4605efde2",
  "a7fb1a698f35ad57f82634ec70553c046ac1378c753225865b62347ee4c1a5c9": "aa7be8061797189042b606729c9faeee45a8d4bc118abcd7b20397a1c42def18",
  "ec3d61222ccde161af072b083d886e7a3e3256337fe5af9877ee4a2289d1b21c": "a0c1fbc14a06a25bd8b2336a0d7a2e999fe2940dca78bfcffeeea5195325c77e"
 },
 "docs/읽기안내/레벨4.md": {
  "12551cac8adfbea3d5ef932237814a44bb9f8c8b2d5b29e46da88116b1fd6d67": "e213f8814007df15ff3d8d536e42da1f518f0808f8651955042a130b5d647b31",
  "3b12e435d4cb06f946bf245ee3bc1859de73198236f1b55867847dc0654dae08": "e64b2fff6c840d7a94e53b71fb47a5b89e128763a6dffc99247eced1ddef9605",
  "9d7e2c84f0709fb8e77eabbd820e0714bdea8c7ccf5e8a791eee77e00bf6d105": "e64b2fff6c840d7a94e53b71fb47a5b89e128763a6dffc99247eced1ddef9605",
  "d9a06cfcadf2b88ce79d6711ed00bce8346766bec9b43a6d1ecf7a53e0d1e4da": "6d3d77f393f57954450e29e030c4b6da17218c1e79cc75a2e78cc07cb4f6b28d"
 },
 "docs/읽기안내/레벨5.md": {
  "04070ffbc4b107d2773145103d750e1e852033a181f598359c29c61bfdb4b74b": "eed7e4964b100c3274d490ccec38f2de2e0d8ab422fd9ebd025f22680c7f4d87",
  "54e0fbfd10bbfc4a42c48a33f16eed84c58806bb601ad53bd4f166e12d1eed28": "4a12c56725020683256b6ad7ec7bcef89a03187222cb6e8289c43eefce1f8eb7",
  "a5f7e637f875a197cf589a7e7fbbd29e70269e5069fbfbe6b513fa1cb4879c1a": "71b8b451f2734723d2afbb3d10c18c99a0083137b7a6cf28cb731d8edcbeb118",
  "f5ca402a4dd00be635246814de2d00decbb3d9928733e016054e2910d8f89a1a": "71b8b451f2734723d2afbb3d10c18c99a0083137b7a6cf28cb731d8edcbeb118"
 },
 "en/README.md": {
  "012f43c71aa64b3217942a1eb5211fdbffd61f058d0ed60a0d0e0c058bc23a09": "d335bfc9810feff5a2d88ce69e8a2fa4dd43010f046c68c0399912174305b1ff",
  "881237cb7d31880124ffb8bb6934494909c3e4b4cc3c9754209e0d53be08ec35": "93b6da2869d9770e436c745fa93aa2d0cf052667e1881dafc3867ad50d85f231",
  "b2c4e64357321165e851ca33eaa8e9e727e26fca088f57f34231177436215a14": "b01ba7947b1d9df6e2d0294a29103993e2fb7b388b65338f76f13530097cf681",
  "fe45e1304247fd001bce8f4a583c3d49deeb3ba9297f6f9fff1360288cb02296": "93b6da2869d9770e436c745fa93aa2d0cf052667e1881dafc3867ad50d85f231"
 },
 "en/docs/levels/level1.md": {
  "8b3e92f4ec68b6eab62113323da007598bc3a621f683f773da71c1cf49b24df6": "7200ff627dbb9cd844e9a4ab8dc1a0855fa1578b03fa14449539fe2284c6798f",
  "b57996ea01c0bc08f256a6160aee837187606d86d3958b3bfb336e7d4871283d": "a91e438bf89d521ce6081876e7fd744ef546ea908f60cee3a0dcdc5e4ae4c719",
  "bf6e03fbedd621c818096fdbcab771cb2921e472398526b1b4a61c6246134e46": "8fe44ba6d41cd1dca8b6fe565943f18aff033273e98d2ad1f216807b7be727e0",
  "db002692062b301003230ac137cceb4fccf6e945f281b433db18b3e189672fed": "a91e438bf89d521ce6081876e7fd744ef546ea908f60cee3a0dcdc5e4ae4c719"
 },
 "en/docs/levels/level2.md": {
  "1fa09b7026c9b17e48fc56e113e60ce544a29d2699adde35eb2601b92c93d877": "3498231454cad6ea986bff5dffcd31bd62ea6d5335e3bd293e034f7cafd34f54",
  "94ebec53189638cf6e9e2a841b6107fbc481663eee52863e35e6a7e259718601": "3498231454cad6ea986bff5dffcd31bd62ea6d5335e3bd293e034f7cafd34f54",
  "a398986bfca549dc09464b8c713b51fdf82d01070ebd546b95adcbf75bb237d2": "1b2aeb072b0b9c8ea04952b10c453c27d4958d9d2e5348c362dca139bcee4cbb",
  "fe26e4c393b3d02ac5d09ac367a97a7a72c026632050d7df92d8bbd45a51566b": "7619e6c554b8e8c1502d8208cb43d2856485818540953f0da8d7dcaf01a65b3e"
 },
 "en/docs/levels/level3.md": {
  "4225aac6740a8c8b4b7f9da4c64030ef635fb8c6c6ba7896d878ca1205d6e0ec": "7115c720cab9435624236c264898d071bd2d777518c49d3a56a12c3b5c87c2ec",
  "5c978f3175fb46714e760604a64e0a461143d5ecfe7b287a28e6d0f393672c64": "d6175687fb0bd1eed274f76310b1b82707d1ca3d92fcde490214ee536bb7b6a9",
  "a4c143f38a4edbf42904c04b56ec7c4cd4cd7c17e72bd261d1f50dc8c024c1c1": "d6175687fb0bd1eed274f76310b1b82707d1ca3d92fcde490214ee536bb7b6a9",
  "b8374eb75df6cad88a0261cc1533c7c813e61220c9570fbe75450f307f2c8ea7": "84f620e9cc53b197571d6ec15d0cd71220f7aafa6e4f6f7be3f31af1a6a06685"
 },
 "en/docs/levels/level4.md": {
  "5f7be9aee2f9c27f5c3377cdee59290c48bc9cc9e9d6c55a7b3d23ef430c8768": "75eac8438f9b7458300971766ccda0ab3cdef8c4235a614c918ebd165f265da8",
  "b2284e47aebefa0ef97d1498cb734a530a993cf2820c85d63eb1556b7458d4f8": "b134a1c2b5f69c485a8da9597c89eef9f34801a20fa61053af41f3d05e1b1ebe",
  "ba98da296a00fc6334acd3caa27cec4f0dde8d8df1faae5f1bd64fb6bb2eddd2": "1aafe23d9eeafb1c06680cd1a5e36a19a95c37b1daf6ef47bffcc3922e2eff84",
  "dada86b38aa3ca50ff948d0ffc3339a8f896948b699acbc7facb512df6ae3dbc": "75eac8438f9b7458300971766ccda0ab3cdef8c4235a614c918ebd165f265da8"
 },
 "en/docs/levels/level5.md": {
  "40b8ae5bb177d2ad9feb09ca00a899d045117eb83b6cc57d972f545e467f7c9c": "6fec0cddc4545e237991392d2bcd02fcfa2ca536d055dd0700f3d3a558f008a7",
  "4f15a80af36b1878e24dbdb3e2ed972338f281d03fff7468e2d87688bc9a2b78": "6fec0cddc4545e237991392d2bcd02fcfa2ca536d055dd0700f3d3a558f008a7",
  "dcbdf19377613e06bcbf73f4d2a5858141401b4ca5458eaabbf9698431d3015d": "2fc171128d1e03679f6066f6e6f1d6958bbb87aca11c8706a81b1d8706c2a899",
  "dd775fa405db0534e4443e1ffc957c06a28f1923bb2a7bc7539415d5af4ef16d": "cb7ed277a223d2f1a83a14b2c5662076b42c17e123ea0146763f88fe9e452013"
 }
}

# Exact whole-file aliases derived from the reviewed readability migration.
WHOLE_DOCUMENT_EDITIONS = {
 "CHANGELOG.md": {
  "66c455f808a637222375de89d7286a77e0e3e3facf53ee19b6df700a6b91d9eb": "451d82a980a7278ed6cbd7d047652347621d305c5f63342e910c20daa0acdef4"
 },
 "assets/calendar-art/themes.md": {
  "84e1f3340d1449cb969947bfe9b387c1f6a813b26bdd289edd6c7b74aed9b089": "77f4b720ff92a7cd9a4f5fb191f19f9786a0addc983846048dd8f5490bf45742"
 },
 "assets/materials/재질_안내.md": {
  "b8e0c06637a4b1ad9ede18eea82b7a430f4b4cf8d14cb93895e4d91b5ef35a0d": "5adae6e55afd47a61f6d7a1fd8c80b2fd09f93fee762fa9d8185e9526e0aaebe"
 },
 "assets/사용법.md": {
  "81fdbcb9e47ce76a21ee9c218e3b68992b09a259126b36d3d62949c6b583f796": "0a9aa34597ad28dc5e8d6de1138e2b4edb9df55e6da43add1c248e54d3fcbd38"
 },
 "docs/Usage.en.md": {
  "deab252a669cf9650613fb8b1e1eca62f4f9fd172d41c23a8cc3263349ac4f0d": "72eb4be62cc6fede2dff581b5cf760055e4c314143dd2f67436ecb733e9c4f98"
 },
 "docs/사용법.md": {
  "7eae14311dc53c463d2de3e58879f0317a40a8e0ff77799c830f73690f78e5bc": "5b4e0f4c75b3e1c57fdd49f064a6515a69212f77d6c7d9674be27b94d813b6f4"
 },
 "docs/연도별_월별_테마_전체.md": {
  "e125a0768ce93f1c487a679e045d2b7fcb9d3fcba927b76f9f407c6b011d2294": "cbb06c17b983a7afc43ff3855fa9f9436a4ff3f0a7cc317a0f8634cc1f0332da"
 }
}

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
  if header:
   current=READER_EDITIONS.get(name,{}).get(current,current)
  elif name in WHOLE_DOCUMENT_EDITIONS:
   current=WHOLE_DOCUMENT_EDITIONS[name].get(current,current)
  if current==row['sha256']:continue
  if current!=row['before_sha256']:raise ValueError('Concurrent change: '+name)
  if header and name in READER_EDITIONS:
   formatted=layout_document(name,d)
   if READER_EDITIONS[name].get(sha(formatted))==row['sha256']:
    d=formatted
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
