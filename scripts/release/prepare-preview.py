"""Prepare immutable public preview assets from verified CI artifacts."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

source, destination = map(Path, sys.argv[1:])
version = json.loads(Path('package.json').read_text())['version']
assert version == '0.5.1', f'Unexpected version {version}'
commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip()


def one(root, pattern):
    matches = list(root.rglob(pattern))
    if len(matches) != 1 or matches[0].stat().st_size == 0:
        raise ValueError(f'Expected exactly one nonempty {pattern} in {root}: {matches}')
    return matches[0]


def digest(file):
    with file.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


windows, ios = source / 'windows', source / 'ios'
win_report = json.loads(one(windows, 'build-outputs.json').read_text(encoding='utf-8-sig'))
reported = {Path(row['path'].replace('\\', '/')).name: row['sha256'].lower() for row in win_report}
nsis = one(windows / 'bundle' / 'nsis', '*.exe')
msi = one(windows / 'bundle' / 'msi', '*.msi')
for artifact in [nsis, msi]:
    if digest(artifact) != reported.get(artifact.name):
        raise ValueError(f'Windows build report SHA mismatch: {artifact.name}')
ipa = one(ios, '*-unsigned.ipa')
assert ipa.name.startswith(f'RubixPlayer-{version}-'), 'Incorrect IPA version filename'
ios_report = json.loads(one(ios, 'build-report.json').read_text())
assert ios_report['sourceCommit'] == commit, 'iOS source revision mismatch'
assert ios_report['signing'] == 'not performed', 'Expected unsigned IPA'
assert ios_report['artifact']['sha256'] == digest(ipa), 'IPA report SHA mismatch'
assert one(ios, f'{ipa.name}.sha256').read_text().split()[0] == digest(ipa), 'IPA checksum mismatch'
destination.mkdir(exist_ok=True)
for src, name in [(nsis, f'RubixPlayer-{version}-windows-x64-setup.exe'), (msi, f'RubixPlayer-{version}-windows-x64.msi'), (ipa, f'RubixPlayer-{version}-ios-arm64-unsigned.ipa')]:
    shutil.copyfile(src, destination / name)
assets = sorted(destination.iterdir())
(destination / 'SHA256SUMS.txt').write_text(''.join(f'{digest(asset)}  {asset.name}\n' for asset in assets))
(destination / 'BUILD-INFO.txt').write_text(f'Version: {version}\nSource commit: {commit}\nWindows installation and physical iOS testing not verified. IPA unsigned.\n')
print(f'Prepared {len(assets)} verified release binaries from {commit}')
