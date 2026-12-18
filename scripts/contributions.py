"""Build a public, author-filtered contribution card. Run with GH_TOKEN set."""
import hashlib
import os
import re
import time
from collections import Counter
from pathlib import Path

import requests

USER = 'xxyux'
api = requests.Session()
api.headers.update(Authorization='Bearer ' + os.environ['GH_TOKEN'])


def get(path):
    for attempt in range(4):
        try:
            res = api.get('https://api.github.com/' + path, timeout=30)
            if res.status_code not in (429, 500, 502, 503, 504):
                res.raise_for_status()
                break
            if attempt == 3:
                res.raise_for_status()
            delay = int(res.headers.get('Retry-After', 2 ** (attempt + 1)))
        except (requests.ConnectionError, requests.Timeout):
            if attempt == 3:
                raise
            delay = 2 ** (attempt + 1)
        time.sleep(delay)
    return res.json()


def pages(path, key=None):
    sep = '&' if '?' in path else '?'
    for page in range(1, 1001):
        data = get(f'{path}{sep}per_page=100&page={page}')
        if isinstance(data, dict) and (data.get('incomplete_results') or data.get('total_count', 0) > 1000):
            raise ValueError('Incomplete GitHub search; split by date before refreshing')
        items = data[key] if key else data
        yield from items
        if len(items) < 100:
            return


def discover():
    commits = {}
    squash_candidates = {}

    def add(repo, item):
        if (item['author'] or {}).get('login') == USER and len(item['parents']) < 2:
            sha = item['sha']
            commits[sha] = repo
            # A fork may carry the same SHA. Keep the upstream association too.
            match = re.search(r'\(#(\d+)\)$', item['commit']['message'].split('\n')[0])
            if match:
                squash_candidates.setdefault(sha, set()).add((repo, int(match[1])))

    for item in pages(f'search/commits?q=author:{USER}+is:public&sort=author-date&order=asc', 'items'):
        if not item['repository']['private']:
            add(item['repository']['full_name'], item)
    print('Indexed commits:', len(commits), flush=True)
    # PRs retain commits when the source branch is deleted, including non-default targets.
    originals = set()
    for pr in pages(f'search/issues?q=author:{USER}+type:pr+is:public', 'items'):
        repo = pr['repository_url'].split('/repos/')[1]
        num = pr['number']
        items = list(pages(f'repos/{repo}/pulls/{num}/commits'))
        if len(items) >= 250:
            raise ValueError('PR exceeds API commit limit')
        for item in items:
            add(repo, item)
        if pr['pull_request']['merged_at'] and any(i['sha'] in commits for i in items):
            originals.add((repo, num))
    print('Including PR commits:', len(commits), flush=True)
    for r in pages(f'users/{USER}/repos?type=owner'):
        if r['private'] or r['visibility'] != 'public':
            continue
        repo = r['full_name']
        for branch in pages(f'repos/{repo}/branches'):
            tip = branch['commit']['sha']
            for item in pages(f'repos/{repo}/commits?author={USER}&sha={tip}'):
                add(repo, item)
        print(repo, len(commits), flush=True)
    for sha, repo in commits.items():
        if not originals.intersection(squash_candidates.get(sha, ())):
            yield repo, sha


EXT = {**dict.fromkeys(['.cc', '.cpp', '.cxx', '.hpp', '.hxx', '.hh', '.inl'], 'C++'),
       '.c': 'C', '.h': 'C/C++ headers', '.py': 'Python', '.pyi': 'Python',
       '.cu': 'CUDA', '.cuh': 'CUDA', '.sh': 'Shell', '.bash': 'Shell',
       '.java': 'Java', '.vue': 'Vue', '.js': 'JavaScript', '.ts': 'TypeScript',
       '.go': 'Go', '.rs': 'Rust', '.rb': 'Ruby', '.kt': 'Kotlin', '.swift': 'Swift',
       '.css': 'CSS', '.html': 'HTML', '.sql': 'SQL', '.cmake': 'CMake'}
SKIP = re.compile(r'(^|/)(build|cmake-build-[^/]+|CMakeFiles|vendor|third_party|node_modules|dist|generated|target)(/|$)', re.I)


def language(path):
    if SKIP.search(path):
        return None
    file = Path(path)
    if file.name == 'CMakeLists.txt':
        return 'CMake'
    if file.name in ('Makefile', 'GNUmakefile'):
        return 'Makefile'
    return EXT.get(file.suffix.lower())


def collect():
    counts = Counter()
    seen = set()
    all_commits = list(discover())
    for n, (repo, sha) in enumerate(all_commits, 1):
        files = list(pages(f'repos/{repo}/commits/{sha}', 'files'))
        if len(files) >= 3000:
            raise ValueError('Commit exceeds GitHub file limit')
        for file in files:
            path = file['filename']
            lang = language(path)
            if not lang or not file['additions']:
                continue
            # Ignore hunk offsets and context when matching cherry-picks and mirrors.
            diff = '\n'.join(line for line in file.get('patch', '').splitlines() if line.startswith(('+', '-')))
            identity = hashlib.sha256(diff.encode()).digest() if diff else file['sha']
            key = (path, identity)
            if key not in seen:
                counts[lang] += file['additions']
                seen.add(key)
        if n % 25 == 0:
            print(f'{n}/{len(all_commits)}', flush=True)
    return counts


if __name__ == '__main__':
    from card import render

    counts = collect()
    print(counts)
    render(counts)
