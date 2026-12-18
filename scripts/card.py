"""Render a single-series, directly labeled contribution card and its data table."""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / 'assets'
THEMES = {
    'dark': ('#1a1b27', '#e3e8ff', '#adb9db', '#5187de', '#303751'),
    'light': ('#ffffff', '#172444', '#465679', '#316bb5', '#e1e7ef'),
}


def card(rows, total, theme):
    bg, ink, muted, blue, rule = THEMES[theme]
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="720" height="250" viewBox="0 0 720 250" role="img" aria-labelledby="title desc">
  <title id="title">My contributions by language</title>
  <desc id="desc">{total:,} added source lines in public commits, including forks and PRs. {'; '.join(f'{escape(k)}: {n:,}' for k, n in rows)}.</desc>
  <rect width="720" height="250" rx="9" fill="{bg}"/>
  <g font-family="Segoe UI, DejaVu Sans, sans-serif" fill="{ink}" font-size="14">
    <text x="24" y="33" font-size="19" font-weight="bold">My contributions by language</text>
    <text x="696" y="33" text-anchor="end" font-weight="bold">{total:,} lines added</text>
    <text x="24" y="56" fill="{muted}" font-size="13">Public commits · Personal repositories, forks and upstream pull requests</text>
    <path d="M24 70H696" stroke="{rule}"/>''']
    scale = 362 / max(n for _, n in rows)
    for i, (name, count) in enumerate(rows):
        y = 91 + i * 26
        width = count * scale
        r = min(4, width / 2)
        ratio = 100 * count / total
        pct = f'{ratio:.1f}%' if ratio >= 0.05 else '&lt;0.1%'
        parts.append(f'''    <g tabindex="0">
      <title>{escape(name)} · {count:,} lines added ({pct})</title>
      <rect x="20" y="{y-13}" width="680" height="26" fill="transparent"/>
      <text x="24" y="{y+5}">{escape(name)}</text>
      <path fill="{blue}" d="M163 {y-5}h{width-r:.3f}q{r:.3f} 0 {r:.3f} {r:.3f}v{10-2*r:.3f}q0 {r:.3f} -{r:.3f} {r:.3f}H163Z"/>
      <text x="614" y="{y+5}" text-anchor="end">{count:,}</text>
      <text x="696" y="{y+5}" text-anchor="end" fill="{muted}">{pct}</text>
    </g>''')
    return '\n'.join(parts) + '\n  </g>\n</svg>\n'


def render(counts):
    total = sum(counts.values())
    if not total:
        raise ValueError('No contributions found; refusing to replace existing card')
    all_rows = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    rows = all_rows if len(all_rows) <= 6 else all_rows[:5] + [('Other', sum(n for _, n in all_rows[5:]))]
    OUT.mkdir(exist_ok=True)
    for theme in THEMES:
        (OUT / f'contributions-{theme}.svg').write_text(card(rows, total, theme))
    table = ['# My contributions by language', '', '| Language | Lines added | Share |', '|---|---:|---:|']
    table.extend(f'| {lang} | {n:,} | {100*n/total:.2f}% |' for lang, n in all_rows)
    table += [f'| **Total** | **{total:,}** | **100%** |', '',
              'Cumulative additions, not current repository size or time spent. Includes non-merge commits attributed to `xxyux` by GitHub in public repository branches (including forks), public PRs by `xxyux` regardless of merge status, and public commits discoverable via GitHub search.', '',
              'Counts recognized source and build files by filename, excluding common generated and dependency directories. Identical SHAs and matching file patches at the same path count once. Modified backports, rewrites, or squash merges can still overlap. Deleted branches and unlinked Git identities may be missing.', '',
              '[Collection and filtering rules](../scripts/contributions.py)']
    (OUT / 'contributions.md').write_text('\n'.join(table) + '\n')
