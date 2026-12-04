#!/usr/bin/env python3
"""Generate self-contained GitHub profile artwork; Python standard library only."""
from pathlib import Path
import base64
import hashlib
import html
import json

ROOT = Path(__file__).resolve().parents[1]
REPOS = json.loads((ROOT / 'data/repos_snapshot.json').read_text())['repositories']
METRICS = json.loads((ROOT / 'data/text_metrics.json').read_text())
LETTERING = json.loads((ROOT / 'data/header_lettering.json').read_text())


def esc(value):
    return html.escape(str(value), quote=True)


def image_data(name):
    return 'data:image/webp;base64,' + base64.b64encode(
        (ROOT / f'assets/materials/{name}.webp').read_bytes()).decode()


def wrap_pixels(text, limit, size):
    lines, line = [], ''
    for char in text:
        trial = line + char
        if sum(METRICS.get(c, .6) for c in trial) * size > limit and line:
            pivot = max(line.rfind(' '), line.rfind('-'))
            if pivot > len(line) * .35:
                lines.append(line[:pivot + 1].rstrip())
                line = line[pivot + 1:] + char
            else:
                lines.append(line)
                line = char
        else:
            line = trial
    if line:
        lines.append(line.strip())
    return lines


def hero(animated=True):
    motion = '''
    <filter id="liquid" x="-3%" y="-5%" width="106%" height="110%" color-interpolation-filters="sRGB">
      <feTurbulence type="fractalNoise" baseFrequency=".003 .008" numOctaves="2" seed="7" result="field">
        <animate attributeName="baseFrequency" values=".003 .008;.004 .006;.003 .008" dur="24s" repeatCount="indefinite"/>
      </feTurbulence>
      <feDisplacementMap in="SourceGraphic" in2="field" scale="5" xChannelSelector="R" yChannelSelector="G">
        <animate attributeName="scale" values="5;13;24;5" keyTimes="0;.43;.68;1" dur="24s" repeatCount="indefinite"/>
      </feDisplacementMap>
    </filter>
    <style>
      @keyframes breathe {0%,100%{opacity:.12}48%{opacity:0}70%{opacity:.04}}
      @keyframes pulse {0%,47%,61%,100%{opacity:0}53%{opacity:.11}}
      @keyframes trace {0%,76%,82%,100%{opacity:0}78%{opacity:.7}80%{opacity:0}}
      @keyframes ripple {0%,54%,85%,100%{opacity:0;transform:scale(.85)}60%{opacity:.27}83%{opacity:0;transform:scale(1.16)}}
      @keyframes watcher {0%,65%,70%,100%{opacity:.97}66%,68%{opacity:.12}}
      .shade{animation:breathe 24s ease-in-out infinite}
      .pulse{animation:pulse 24s ease-in-out infinite}
      .trace{animation:trace 29s linear infinite}
      .ripple{animation:ripple 24s ease-out infinite;transform-origin:1030px 345px}
      .ripple.second{animation-delay:1.2s}
      .watcher{animation:watcher 31s ease-in-out infinite}
      .still{display:none}
      @media(prefers-reduced-motion:reduce){.moving,.shade,.pulse,.trace,.ripple,.watcher{display:none}.still{display:inline}}
    </style>''' if animated else ''
    art = image_data('mercury')
    letters = ''.join(
        f'<path d="{LETTERING[word]["path"]}" transform="translate(64 {y})" fill="url(#type)"/>'
        for word, y in [('Zero', 173), ('Azimuth', 251), ('Ξ Θ Ϛ Σ Ψ Ϗ Ϟ', 308)]
    )
    layers = '''<use href="#art" class="moving" filter="url(#liquid)"/>
      <use href="#art" class="still"/>
      <rect class="shade" width="1440" height="480" fill="#000" opacity=".1"/>
      <ellipse class="pulse" cx="1000" cy="280" rx="220" ry="155" fill="url(#flash)" opacity="0"/>
      <ellipse class="watcher" cx="1280" cy="140" rx="60" ry="87" fill="url(#mist)" opacity=".97"/>
      <path class="ripple" d="M480 410 C610 365 711 435 850 409 S1120 362 1270 399 S1430 432 1520 414" fill="none" stroke="url(#comet)" stroke-width=".7" opacity="0"/>
      <path class="ripple second" d="M420 443 C592 406 695 470 855 441 S1121 400 1300 437 S1451 466 1560 440" fill="none" stroke="url(#comet)" stroke-width=".6" opacity="0"/>
      <path class="trace" d="M1273 94 L1393 46" fill="none" stroke="url(#comet)" stroke-width=".65" opacity="0"/>''' if animated else '<use href="#art"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="3840" height="1280" viewBox="0 0 1440 480" role="img" aria-label="Zero Azimuth — Ξ Θ Ϛ Σ Ψ Ϗ Ϟ">
      <title>Zero Azimuth</title><desc>Ξ Θ Ϛ Σ Ψ Ϗ Ϟ. Liquid mercury and smoked black glass in a dark volume.</desc>
      <defs>
        <image id="art" width="1440" height="480" href="{art}"/>
        <linearGradient id="type" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#f0f3f5"/><stop offset="1" stop-color="#b6bec5"/></linearGradient>
        <radialGradient id="flash"><stop stop-color="#d9edf9"/><stop offset=".18" stop-color="#a1c2d8" stop-opacity=".25"/><stop offset="1" stop-color="#8fb6d2" stop-opacity="0"/></radialGradient>
        <radialGradient id="mist"><stop stop-color="#000"/><stop offset=".5" stop-color="#000" stop-opacity=".9"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>
        <linearGradient id="comet"><stop stop-color="#a4cce9" stop-opacity="0"/><stop offset="1" stop-color="#e5f5ff"/></linearGradient>
        {motion}
      </defs>
      <rect width="1440" height="480" fill="#000"/>
      {layers}
      <g aria-hidden="true">{letters}</g>
    </svg>'''


def tile(repo, compact=False):
    w = 400 if compact else 960
    tx = 29 if compact else 53
    title_size = 22 if compact else 32
    desc_size = 16 if compact else 23
    title_step = 29 if compact else 41
    desc_step = 25 if compact else 34
    glyph = 54 if compact else 85
    title_lines = wrap_pixels(repo['name'], w - tx * 2 - glyph - 22, title_size)
    desc_lines = wrap_pixels(repo['description'], w - tx * 2 - 10, desc_size)
    title_y = 58 if compact else 77
    desc_y = title_y + len(title_lines) * title_step + (13 if compact else 17)
    h = max(232 if compact else 284, desc_y + (len(desc_lines) - 1) * desc_step + (43 if compact else 62))
    title = ''.join(f'<tspan x="{tx}" dy="{0 if i == 0 else title_step}">{esc(t)}</tspan>' for i, t in enumerate(title_lines))
    desc = ''.join(f'<tspan x="{tx}" dy="{0 if i == 0 else desc_step}">{esc(t)}</tspan>' for i, t in enumerate(desc_lines))
    gx, gy = w - tx - glyph, 32 if compact else 38
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(repo['name'] + ': ' + repo['description'])}">
      <title>{esc(repo['name'])}</title><desc>{esc(repo['description'])}</desc>
      <defs>
        <linearGradient id="etch" x1=".15" y1="0" x2=".9" y2="1"><stop stop-color="#e9f2f8"/><stop offset=".24" stop-color="#8f9ca8"/><stop offset=".45" stop-color="#31404a"/><stop offset=".73" stop-color="#b3c3ce"/><stop offset="1" stop-color="#536674"/></linearGradient>
        <linearGradient id="scrim" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#000" stop-opacity="0"/><stop offset=".5" stop-color="#000" stop-opacity=".12"/><stop offset="1" stop-color="#000" stop-opacity=".46"/></linearGradient>
      </defs>
      <rect width="{w}" height="{h}" fill="#000"/>
      <image width="{w}" height="{h}" href="{image_data('black-glass')}" preserveAspectRatio="none"/>
      <rect x="{w * .025}" y="{h * .065}" width="{w * .95}" height="{h * .86}" fill="url(#scrim)"/>
      <g transform="translate({gx} {gy}) scale({glyph / 100})" aria-hidden="true">
        <path d="{repo['symbol_path']}" transform="translate(.7 .9)" fill="#000" stroke="#000" stroke-width=".7"/>
        <path d="{repo['symbol_path']}" fill="url(#etch)" fill-opacity=".72" stroke="url(#etch)" stroke-width=".24"/>
      </g>
      <g font-family="Arial,Helvetica,sans-serif">
        <text x="{tx}" y="{title_y}" fill="#e8edf0" font-size="{title_size}" letter-spacing="-.35">{title}</text>
        <text x="{tx}" y="{desc_y}" fill="#b5c0c9" font-size="{desc_size}">{desc}</text>
      </g>
    </svg>'''


def versioned(path):
    digest = hashlib.sha256((ROOT / path).read_bytes()).hexdigest()[:10]
    return './' + path + '?v=' + digest


def build():
    (ROOT / 'assets/tiles/mobile').mkdir(parents=True, exist_ok=True)
    for repo in REPOS:
        for prefix, compact in [('', False), ('mobile/', True)]:
            (ROOT / f'assets/tiles/{prefix}{repo["name"]}.svg').write_text(tile(repo, compact))
    for name, animated in [('mercury-profile.svg', True), ('mercury-profile-still.svg', False)]:
        (ROOT / 'assets' / name).write_text('\n'.join(line.rstrip() for line in hero(animated).splitlines()) + '\n')
    rows = []
    for r in REPOS:
        desktop = versioned(f'assets/tiles/{r["name"]}.svg')
        mobile = versioned(f'assets/tiles/mobile/{r["name"]}.svg')
        rows.append(f'<a href="{r["url"]}"><picture><source media="(max-width: 600px)" srcset="{mobile}"/><img src="{desktop}" alt="{esc(r["name"] + ": " + r["description"])}" width="100%" /></picture></a>')
    readme = '<div align="center">\n<picture><source media="(prefers-reduced-motion: reduce)" srcset="' + versioned('assets/mercury-profile-still.svg') + '"/><img src="' + versioned('assets/mercury-profile.svg') + '" width="100%" alt="Zero Azimuth — Ξ Θ Ϛ Σ Ψ Ϗ Ϟ"/></picture>\n\n'
    readme += '<a href="#repositories">Repositories</a> &nbsp; · &nbsp; <a href="#statement">Statement</a>\n</div>\n\n## Repositories\n\n'
    readme += '\n\n'.join(rows)
    readme += '\n\n## Statement\n\n<details>\n<summary>Read</summary>\n\n' + (ROOT / 'data/original_statement.md').read_text().strip() + '\n\n</details>\n\n'
    links = [('ORCID', 'https://orcid.org/0009-0001-2102-3821'), ('DOI', 'https://doi.org/10.5281/zenodo.22057113'), ('zeroisthe.one', 'https://zeroisthe.one'), ('YouTube', 'https://www.youtube.com/@ZeroAzimuthVivifactor'), ('LinkedIn', 'https://www.linkedin.com/in/zeroazimuthvivifactor')]
    readme += '<p align="center">' + ' &nbsp; · &nbsp; '.join(f'<a href="{u}">{n}</a>' for n, u in links) + '</p>\n'
    (ROOT / 'README.md').write_text(readme)
    print(f'Built {len(REPOS)} repository tiles in two responsive sizes and the native GitHub profile.')


if __name__ == '__main__':
    build()
