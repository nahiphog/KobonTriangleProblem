"""Verify archive bytes and every manifest member without extracting paths."""
import hashlib,json,tarfile
from pathlib import Path

def verify(root,archive,metadata,manifest):
    meta=json.loads((root/metadata).read_text());path=root/archive
    assert path.stat().st_size==meta['size']
    assert hashlib.sha256(path.read_bytes()).hexdigest()==meta['sha256']
    with tarfile.open(path,'r:gz') as tar:
        rows=json.load(tar.extractfile(manifest));members={m.name:m for m in tar.getmembers()}
        assert len(rows)==meta['files']
        for row in rows:
            name=row['path'];assert not name.startswith('/') and '..' not in Path(name).parts
            member=members[name];assert member.isfile() and member.size==row['size']
            assert hashlib.sha256(tar.extractfile(member).read()).hexdigest()==row['sha256']
    return dict(archive=archive,files=len(rows),bytes=meta['size'],all_hashes_verified=True)

if __name__=='__main__':
    P=Path(__file__).resolve().parent/'out'
    tasks=[('runpod-completed-research.tar.gz','runpod-completed-archive.json','completed-research-manifest.json'),
           ('runpod-kernel-covers.tar.gz','runpod-covers-archive.json','kernel-covers-manifest.json')]
    if (P/'runpod-final-research.tar.gz').exists():tasks.append(('runpod-final-research.tar.gz','runpod-final-archive.json','final-research-manifest.json'))
    rows=[verify(P,*task) for task in tasks]
    (P/'runpod-archive-integrity.json').write_text(json.dumps(dict(all_passed=True,archives=rows),indent=2))
    print(json.dumps(rows))
