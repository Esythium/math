import pathlib,hashlib,json,re,collections,subprocess,sys
subprocess.run([sys.executable,"build_site.py"],check=True)
subprocess.run([sys.executable,"build_research.py"],check=True)
p=pathlib.Path
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
for f in p('.').rglob('*.md'):
 for q in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf8')):
  if not q.startswith('http'): assert (f.parent/q).exists(),(f,q)
a=json.loads(p('catalog/P003.json').read_text(encoding='utf8'))
assert len(a)==len({x[1] for x in a})==1103
for d,i,s,old,t in a: assert i in p('catalog/'+d[:7]+'.md').read_text(encoding='utf8')
print('links and records OK')
for f in p('preprints').rglob('*.tex'):
 for q in re.findall(r'\\input\{([^}]+)\}',f.read_text(encoding='utf8')):
  assert q=='glyphtounicode' or (f.parent/(q+'.tex')).exists()
print('TeX local inputs OK')
files=sorted(f for f in p('.').rglob('*') if f.is_file() and '.git' not in f.parts and f.name!='SHA256SUMS')
s=''.join(sha(f)+'  '+f.as_posix()+'\n' for f in files)
if '--write' in sys.argv:p('SHA256SUMS').write_bytes(s.encode())
assert s==p('SHA256SUMS').read_text(encoding='utf8')
print(len(files),'checksums OK')
