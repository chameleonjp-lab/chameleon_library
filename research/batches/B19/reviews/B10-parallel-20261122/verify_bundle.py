from pathlib import Path
import hashlib,json,zipfile
p=Path(__file__).resolve().parent
m=json.loads((p/'bundle-manifest.json').read_text())
archive=p/m['zip']
assert hashlib.sha256(archive.read_bytes()).hexdigest()==m['zip_sha256']
with zipfile.ZipFile(archive) as z:
 assert len(z.namelist())==len(set(z.namelist()))==m['file_count']
 assert sorted(z.namelist())==sorted(e['path'] for e in m['files'])
 for e in m['files']:
  path=Path(e['path'])
  assert not path.is_absolute() and '..' not in path.parts
  b=z.read(e['path'])
  assert len(b)==e['bytes'] and hashlib.sha256(b).hexdigest()==e['sha256']
  assert path.suffix in ['.json','.md']
  if path.suffix=='.json':json.loads(b)
print(json.dumps({'result':'pass','files':m['file_count'],'zip_sha256':m['zip_sha256'],'canonical_records_registered':False},ensure_ascii=False))
