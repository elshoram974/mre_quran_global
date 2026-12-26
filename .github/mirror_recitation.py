"""Publishes a second copy of one reciter's surah files as a GitHub release.

Run by the workflow beside it: python3 mirror_recitation.py <reciter>/<moshaf>.
The files come from mp3quran.net and are stored byte for byte, so the ayah
times the app has for them hold for the copy too. A file is uploaded only when
its size is the one in recitation-mirrors.json; a file already there with that
size is left alone, so a run that stopped half way is run again.
"""

import json
import os
import pathlib
import subprocess
import sys
import tempfile

SOURCE = 'https://cdn.mp3quran.net/audio/'
HERE = pathlib.Path(__file__).resolve().parent


def gh(*args, check=True):
    return subprocess.run(
        ['gh', *args], check=check, capture_output=True, text=True
    )


def assets(repo, tag):
    """The release's files by name, or None when there is no release."""
    found = gh('api', f'repos/{repo}/releases/tags/{tag}', check=False)
    if found.returncode != 0:
        return None
    release = json.loads(found.stdout)['id']
    files, page = {}, 1
    while True:
        batch = json.loads(
            gh(
                'api',
                f'repos/{repo}/releases/{release}/assets?per_page=100&page={page}',
            ).stdout
        )
        for asset in batch:
            files[asset['name']] = asset
        if len(batch) < 100:
            return files
        page += 1


def fetch(url, path, size):
    subprocess.run(
        [
            'curl', '--silent', '--show-error', '--fail', '--location',
            '--retry', '5', '--retry-delay', '10', '--retry-all-errors',
            '--max-time', '600', '--output', path, url,
        ],
        check=True,
    )
    got = os.path.getsize(path)
    if got != size:
        sys.exit(f'{url}: {got} bytes, expected {size}')


def main():
    voice = sys.argv[1]
    sizes = json.loads((HERE / 'recitation-mirrors.json').read_text())[voice]
    repo = os.environ['GITHUB_REPOSITORY']
    tag = 'recitations-' + voice.replace('/', '-')
    there = assets(repo, tag)
    if there is None:
        gh(
            'release', 'create', tag,
            '--repo', repo,
            '--target', os.environ['GITHUB_SHA'],
            '--title', f'Recitation mirror: {voice}',
            '--notes',
            f'A second copy of the surah files at {SOURCE}{voice}/ '
            '(mp3quran.net), byte for byte, for the Mushafi app to use when '
            'the first address does not answer. SHA256SUMS lists every file.',
            '--latest=false',
        )
        there = {}
    with tempfile.TemporaryDirectory() as folder:
        for surah, size in enumerate(sizes, start=1):
            name = f'{surah:03}.mp3'
            if there.get(name, {}).get('size') == size:
                continue
            path = os.path.join(folder, name)
            fetch(f'{SOURCE}{voice}/{name}', path, size)
            gh('release', 'upload', tag, path, '--repo', repo, '--clobber')
            os.remove(path)
            print(f'{voice} {name} uploaded', flush=True)
        there = assets(repo, tag)
        wrong = [
            f'{s:03}.mp3'
            for s, size in enumerate(sizes, start=1)
            if there.get(f'{s:03}.mp3', {}).get('size') != size
        ]
        if wrong:
            sys.exit(f'{voice}: missing or wrong: {" ".join(wrong)}')
        sums = os.path.join(folder, 'SHA256SUMS')
        with open(sums, 'w') as out:
            for surah in range(1, 115):
                name = f'{surah:03}.mp3'
                digest = there[name]['digest'].removeprefix('sha256:')
                out.write(f'{digest}  {name}\n')
        gh('release', 'upload', tag, sums, '--repo', repo, '--clobber')
    print(f'{voice}: all 114 surahs published')


if __name__ == '__main__':
    main()
