#!/usr/bin/env python3
"""トップの一番上の写真の候補を、PCとスマホの枠でどう切れるか1枚の一覧にする。

使い方: python3 build.py のあとに
    python3 tools/hero_sheet.py [--open]
外したもの（HERO_EXCLUDE）も並べるときは ADP_HERO_ALL=1 python3 build.py のあとに。終わったら普通に build し直す。
_crop/hero_sheet.html ができる（公開しない。.gitignore の _crop/）。
左＝元の写真（灰色の地に全体）、中＝PCの枠（約1032×640）、右＝スマホの枠（3:4）。
位置は build.py の HERO_POS、外すものは HERO_EXCLUDE で直す。
"""
import html, json, os, re, subprocess, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(BASE, 'site')


def main():
    src = open(os.path.join(SITE, 'index.html'), encoding='utf-8').read()
    m = re.search(r'var L=(\[.*?\]);', src)
    if not m:
        sys.exit('site/index.html にトップの写真の一覧が見つからない。先に python3 build.py')
    items = json.loads(m.group(1))
    rows = []
    for n, h in enumerate(items):
        url = 'file://' + os.path.join(SITE, h['src'])
        name = html.escape(h['title'] or 'アガベ（JavaScriptが無いときもこれ）')
        pos = html.escape(h['pos'])
        pos_sp = html.escape(h.get('pos_sp') or h['pos'])
        if h.get('out'):
            name += f'<em>外している：{html.escape(h["out"])}</em>'
        rows.append(f'''<div class="row"><div class="lab">{n}. {name}<small>PC {pos}／スマホ {pos_sp}</small></div>
<div class="orig"><img src="{url}"></div>
<div class="pc"><img src="{url}" style="object-position:{pos}"></div>
<div class="sp"><img src="{url}" style="object-position:{pos_sp}"></div></div>''')
    page = '''<!DOCTYPE html><html lang="ja"><meta charset="utf-8"><style>
body{font-family:-apple-system,sans-serif;margin:16px;background:#fff;color:#111}
.head,.row{display:flex;gap:16px;align-items:flex-start;margin-bottom:14px}
.head div{font-size:12px;color:#666}
.lab{width:180px;font-size:14px;font-weight:700}.lab em{display:block;font-style:normal;color:#c00;font-size:12px;margin-top:4px}.lab small{display:block;font-weight:400;color:#888;margin-top:4px}
.orig{width:240px;height:240px;background:#bbb;display:flex;align-items:center;justify-content:center}
.orig img{max-width:240px;max-height:240px}
.pc img{width:387px;height:240px;object-fit:cover;display:block}
.sp img{width:180px;height:240px;object-fit:cover;display:block}
</style><body>
<div class="head"><div style="width:180px">事例（位置）</div><div style="width:240px">元の写真（灰色の地）</div><div style="width:387px">PCの枠</div><div style="width:180px">スマホの枠</div></div>
''' + '\n'.join(rows) + '</body></html>'
    out = os.path.join(BASE, '_crop', 'hero_sheet.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(page)
    print(out)
    if '--open' in sys.argv:
        subprocess.run(['open', out])


if __name__ == '__main__':
    main()
