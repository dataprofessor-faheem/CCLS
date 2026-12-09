from pathlib import Path
import csv, hashlib, zipfile, argparse, shutil
root = Path(__file__).resolve().parent
p = argparse.ArgumentParser()
p.add_argument('--reassemble-npass', action='store_true')
args = p.parse_args()
def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()
with (root/'SHA256_MANIFEST.csv').open(encoding='utf8') as f:
    for r in csv.DictReader(f):
        file = root/r['path']
        if file.stat().st_size != int(r['bytes']) or digest(file) != r['sha256']:
            raise SystemExit(f"Integrity error: {file}")
print('Repository checksum verification passed.')
out = root/'extracted'
for a in (root/'evidence').glob('*.zip'):
    with zipfile.ZipFile(a) as z:
        if z.testzip() is not None:
            raise SystemExit(f"Corrupt archive: {a}")
        target = (out/a.stem).resolve()
        for member in z.infolist():
            if not (target/member.filename).resolve().is_relative_to(target):
                raise SystemExit(f"Unsafe member: {member.filename}")
        z.extractall(target)
        print(f"Extracted {a.name}")
if args.reassemble_npass:
    folder = root/'source_inputs_pending_permission'
    dest = out/'CCLS_NPASS_Complete_Evidence.zip'
    parts = sorted(folder.glob('CCLS_NPASS_Complete_Evidence.zip.part*'))
    if len(parts) != 2:
        raise SystemExit('Missing source archive parts')
    with dest.open('wb') as f:
        for part in parts:
            with part.open('rb') as src:
                shutil.copyfileobj(src, f)
    expected = (folder/'README.md').read_text().split('SHA-256 of intact original: ')[1].strip()
    if digest(dest) != expected:
        raise SystemExit('Source archive digest mismatch')
    print('NPASS original input reconstructed and verified:', dest)
