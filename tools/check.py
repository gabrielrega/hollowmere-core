#!/usr/bin/env python3
"""Compare the Hollowmere games with canon.json.

Usage: python3 tools/check.py [folder that holds the hollowmere-* clones]
Exits 1 if a game differs in a way that canon.json does not list under "known".
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
CANON = json.loads((HERE / 'canon.json').read_text(encoding='utf-8'))


def want(key, default):
    """What canon asks of this game: its own variant if it has one, else the shared value."""
    return CANON['variants'].get(key, {}).get('value', default)


squash = lambda s: re.sub(r'\s+', '', s).lower()


def tokens(html):
    root = re.search(r':root\s*\{(.*?)\}', html, re.S)
    return dict(re.findall(r'(--[\w-]+)\s*:\s*([^;}]+)', root[1])) if root else {}


def compare(game, folder):
    """Yield (key, message) for every difference."""
    html = (folder / 'index.html').read_text(encoding='utf-8')

    theme = CANON['themes'][CANON['games'][game]]
    found = tokens(html)
    if not found:
        yield f'{game} tokens', 'no :root block found'
    for name, value in found.items():
        key = f'{game} token {name}'
        if name in theme and squash(value) != squash(want(key, theme[name])):
            yield key, f'{value.strip()}, canon {want(key, theme[name])}'

    owner = {n: k for k, p in CANON['peoples'].items() for n in p['names']}
    seen = 0
    for m in re.finditer(r"^\s*(\w+):\{label:'[^\n]*?names:\[([^\]]*)\]([^\n]*)", html, re.M):
        kind, names, rest = m.groups()
        if kind not in CANON['peoples']:
            yield f'{game} people {kind}', 'a people that canon does not have'
            continue
        seen += 1
        people = CANON['peoples'][kind]
        for name in re.findall(r"'([^']+)'", names):
            if game == 'guild' and name in CANON['not_for_hire']:
                yield f'guild hires {name}', 'canon says not for hire'
            if name not in owner:
                yield f'{game} name {name}', f'new {kind}, not in canon'
            elif owner[name] != kind:
                yield f'{game} name {name}', f'is a {kind} here, canon says {owner[name]}'
        for part in ('body', 'trim', 'skin'):
            got = re.search(part + r':0x([0-9a-fA-F]{6})', rest)
            if got and '#' + got[1].lower() != people[part]:
                yield f'{game} {kind} {part}', f'#{got[1]}, canon {people[part]}'
        hat = re.search(r"hat:'(\w+)'", rest)
        if hat and hat[1] != people['hat']:
            yield f'{game} {kind} hat', f'{hat[1]}, canon {people["hat"]}'
        scale = re.search(r'scale:([\d.]+)', rest)
        size = float(scale[1]) if scale else 1.0
        key = f'{game} {kind} scale'
        if size != want(key, people['scale']):
            yield key, f'{size}, canon {want(key, people["scale"])}'
    if game != 'almanac' and seen != len(CANON['peoples']):
        yield f'{game} peoples', f'read {seen} of {len(CANON["peoples"])}; has ARCH changed shape?'

    regulars = {r['name']: r for r in CANON['regulars'].values()}
    for kind, name, scarf in re.findall(r"\{arch:'(\w+)', name:'([^']+)'[^\n]*?scarf:0x([0-9a-fA-F]{6})", html):
        if name not in regulars:
            yield f'{game} regular {name}', 'not in canon'
        elif (kind, '#' + scarf.lower()) != (regulars[name]['people'], regulars[name]['scarf']):
            yield f'{game} regular {name}', 'people or scarf differs from canon'

    if game == 'guild':
        block = re.search(r'const REGULARS = \{([^}]*)\}', html)
        found = dict(re.findall(r"'([^']+)':'(\w+)'", block[1])) if block else {}
        if found != {r['name']: r['temperament'] for r in CANON['regulars'].values() if 'temperament' in r}:
            yield 'guild temperaments', f'{found or "none set"}, canon differs'

    for label, table in (('item', 'items'), ('place', 'places')):
        field = 'base' if label == 'item' else 'road'
        for key, name in re.findall(r"^\s*(\w+):\{name:'([^']+)', " + field + ':', html, re.M):
            if CANON[table].get(key) != name:
                yield f'{game} {label} {key}', f'"{name}", canon "{CANON[table].get(key)}"'

    three = re.search(r'three\.js/(r\d+)/', html)
    if not three or three[1] != CANON['three']:
        yield f'{game} three.js', f'{three[1] if three else "not found"}, canon {CANON["three"]}'

    manifest = json.loads((folder / 'manifest.webmanifest').read_text(encoding='utf-8'))
    for field in ('background_color', 'theme_color'):
        if manifest.get(field) != CANON['manifest_colour']:
            yield f'{game} manifest {field}', f'{manifest.get(field)}, canon {CANON["manifest_colour"]}'
    ground = re.search(r'<rect[^>]*fill="(#\w+)"', (folder / 'icons/icon.svg').read_text(encoding='utf-8'))
    if not ground or ground[1] != CANON['icon_ground'][game]:
        yield f'{game} icon ground', f'{ground[1] if ground else "not found"}, canon {CANON["icon_ground"][game]}'
    text = ''.join(p.read_text(encoding='utf-8') for p in folder.glob('LICENSE*'))
    if 'No machine learning use' not in text or 'PolyForm Noncommercial' not in text:
        yield f'{game} license', 'is missing the shared terms'


def main():
    base = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent
    new, met, checked = [], set(), 0
    for game in CANON['games']:
        folder = base / f'hollowmere-{game}'
        if not (folder / 'index.html').exists():
            print(f'-- {game}: not found in {base}, skipped')
            continue
        checked += 1
        for key, message in compare(game, folder):
            if key in CANON['known']:
                met.add(key)
                print(f'known  {key}: {message} ({CANON["known"][key]})')
            else:
                new.append(key)
                print(f'NEW    {key}: {message}')
    if checked == len(CANON['games']):
        for key in sorted(set(CANON['known']) - met):
            print(f'settled {key}: no longer differs, remove it from "known"')
    print(f'{checked} games checked, {len(new)} new differences, {len(met)} known')
    return 1 if new or not checked else 0


if __name__ == '__main__':
    sys.exit(main())
