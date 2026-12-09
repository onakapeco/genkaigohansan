"""Create the FTP upload ZIP and a separate complete-source ZIP."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import hashlib
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'deliverables'
OUTPUT.mkdir(exist_ok=True)
subprocess.run([sys.executable, str(ROOT / 'scripts/verify.py')], check=True)
archives = []

for kind in ('ftp', 'source'):
    archive = OUTPUT / f'genkai-gohansan-{kind}.zip'
    base = ROOT / 'site' if kind == 'ftp' else ROOT
    with ZipFile(archive, 'w', ZIP_DEFLATED) as zipped:
        for file in sorted(base.rglob('*')):
            if not file.is_file():
                continue
            relative = file.relative_to(base)
            if any(part in {'.git', 'deliverables', 'node_modules', '__pycache__', '.DS_Store'} for part in relative.parts):
                continue
            zipped.write(file, str(relative))
    with ZipFile(archive) as zipped:
        assert zipped.testzip() is None, f'ZIP checksum failure: {archive}'
        if kind == 'ftp':
            assert 'index.html' in zipped.namelist(), 'FTP ZIP must open at index.html'
            with tempfile.TemporaryDirectory(prefix='genkai-ftp-check-') as temp:
                zipped.extractall(temp)
                subprocess.run([sys.executable, str(ROOT / 'scripts/verify.py'), temp], check=True)
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    archives.append(f'{digest}  {archive.name}')
    print(f'{archive.name}: {archive.stat().st_size:,} bytes, integrity PASS')

(OUTPUT / 'SHA256SUMS.txt').write_text('\n'.join(archives) + '\n')
