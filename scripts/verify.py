"""Verify a clean publication with Python 3.11+ on Ubuntu."""
import sys
sys.dont_write_bytecode = True
import documents
import market
import records
import risk
import settlement
from records import ROOT, require, sha

MANIFEST = ROOT/'proof/records.sha256'
FIXED = {
    '.gitattributes', '.gitignore', '.github/workflows/verify.yml', 'README.md',
    *(f'scripts/{name}.py' for name in ('verify','records','risk','documents','settlement','market')),
    *(f'data/docs/{name}' for name in documents.DOCUMENTS),
    *(f'data/risk/{name}' for name in ('execution_daily.csv','stress_daily.csv','stress.csv','stress.md')),
}


def emit(path, data, build):
    if build and (not path.exists() or path.read_bytes()!=data):
        path.write_bytes(data)
    require(path.read_bytes()==data, 'Mismatch '+path.relative_to(ROOT).as_posix())


def check(build=False, marks=None):
    receipts, proofs = settlement.validated()
    files, rows, years = records.output(receipts)
    files[market.PATH], stages = market.render(receipts, marks)
    files[ROOT/'README.md'] = documents.readme(rows, years, market.overview(stages))
    for path, data in files.items():
        emit(path, data, build)
    risk.verify()
    if build and not MANIFEST.exists():
        MANIFEST.touch()
    documents.verify(rows)
    allowed = {ROOT/name for name in FIXED} | set(files) | proofs
    seen = set()
    for top in ROOT.iterdir():
        if top.name=='.git':
            continue
        for p in ([top] if not top.is_dir() or top.is_symlink() else top.rglob('*')):
            require(not p.is_symlink(), 'Unexpected symbolic link')
            if not p.is_file() or p==MANIFEST:
                continue
            if p.parent==ROOT/'scripts/__pycache__' and p.suffix=='.pyc':
                continue
            seen.add(p)
    require(allowed==seen and not MANIFEST.is_symlink(), 'Unexpected or absent publication files')
    digest = ''.join(f'{sha(p.read_bytes())}  {p.relative_to(ROOT).as_posix()}\n'
                     for p in sorted(allowed, key=lambda p:p.relative_to(ROOT).as_posix()))
    emit(MANIFEST, digest.encode(), build)
    print(f"Verified {len(allowed)} file hashes and {len(rows)} dates, including "
          f"{sum(r['status']=='settled' for r in rows)} priced days.")


if __name__=='__main__':
    check()
