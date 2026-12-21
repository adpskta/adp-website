#!/usr/bin/env python3
"""事例の「使った素材」の切り抜き場所を、手で選ぶページをつくる道具。

使い方（リポジトリの直下で）:
  python3 tools/crop_picker.py kitakamakura          # 1件
  python3 tools/crop_picker.py --all                 # MATERIALS に書いてある事例を全部
  python3 tools/crop_picker.py kitakamakura --open   # つくって、Orcaの中のブラウザで開く

できるもの: _crop/<事例>.html（1つのファイルに写真も全部入っている。外のファイル・ネットは使わない）
  - 写真を選び、枠をドラッグで決める。枠ごとに部位・素材名・仕上げを書く。枠の追加・消去ができる
  - build.py に今入っている切り抜きを、最初から枠で出す
  - 結果は build.py の MATERIALS と同じ形の文字で出る。「コピー」ボタンか、下の欄から写して
    build.py の MATERIALS['<事例>'] を置き換える
_crop/ は .gitignore 済み（公開リポジトリに入れない。素材名は見積の言葉なので）。
"""
import argparse
import ast
import base64
import io
import json
import os
import pathlib
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMGROOT = os.path.join(ROOT, 'site', 'assets', 'img')
OUTDIR = os.path.join(ROOT, '_crop')
MAX_SIDE = 1400          # 埋め込む写真の長辺
MAX_IMG = 8 * 1024 * 1024
MAX_PAGE = 16 * 1024 * 1024


def load_build_data():
    """build.py を実行せずに、MATERIALS と PROJECTS（事例名）だけを読む"""
    src = open(os.path.join(ROOT, 'build.py'), encoding='utf-8').read()
    tree = ast.parse(src)
    out = {}
    for node in tree.body:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            name = node.targets[0].id
            if name in ('MATERIALS', 'PROJECTS'):
                out[name] = ast.literal_eval(node.value)
    titles = {v[0]: v[1] for v in out.get('PROJECTS', {}).values()}
    return out['MATERIALS'], titles


def photo_num(fname):
    return fname.split('.')[0].split('_')[0]


def embed(path):
    from PIL import Image, ImageOps
    im = ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    w, h = im.size
    for q, side in ((80, MAX_SIDE), (72, 1200), (65, 1000)):
        im2 = im.copy()
        im2.thumbnail((side, side), Image.LANCZOS)
        buf = io.BytesIO()
        im2.save(buf, 'JPEG', quality=q, optimize=True)
        if buf.tell() <= MAX_IMG:
            break
    return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode('ascii'), w, h


def make(slug, materials, titles):
    d = os.path.join(IMGROOT, slug)
    if not os.path.isdir(d):
        sys.exit(f'写真のフォルダがない: {d}（先に python3 build.py）')
    files = sorted(f for f in os.listdir(d) if f.lower().endswith(('.jpg', '.jpeg', '.png')))
    photos = []
    for f in files:
        uri, w, h = embed(os.path.join(d, f))
        photos.append({'num': photo_num(f), 'file': f, 'src': uri, 'w': w, 'h': h})
    nums = {p['num'] for p in photos}
    boxes = []
    for m in materials.get(slug, []):
        if m['photo'] not in nums:
            print(f'  注意: 写真 {m["photo"]} がない（{m["name"]}）。枠は出さない', file=sys.stderr)
            continue
        boxes.append({'photo': m['photo'], 'part': m.get('part', ''), 'name': m.get('name', ''),
                      'finish': m.get('finish', ''), 'crop': list(m['crop'])})
    data = {'slug': slug, 'title': titles.get(slug, slug), 'photos': photos, 'boxes': boxes}
    page = HTML.replace('__DATA__', json.dumps(data, ensure_ascii=False).replace('</', '<\\/'))
    page = page.replace('__TITLE__', titles.get(slug, slug))
    os.makedirs(OUTDIR, exist_ok=True)
    out = os.path.join(OUTDIR, f'{slug}.html')
    with open(out, 'w', encoding='utf-8') as fp:
        fp.write(page)
    size = os.path.getsize(out)
    if size > MAX_PAGE:
        print(f'  注意: {out} が {size/1e6:.1f}MB（16MBを超えた）', file=sys.stderr)
    print(f'{out}  写真{len(photos)}枚・枠{len(boxes)}個・{size/1e6:.1f}MB')
    return out


def main():
    ap = argparse.ArgumentParser(description='切り抜き選びのページをつくる')
    ap.add_argument('slugs', nargs='*', help='事例（例: kitakamakura）')
    ap.add_argument('--all', action='store_true', help='MATERIALS にある事例を全部')
    ap.add_argument('--open', action='store_true', help='つくったページをOrcaの中のブラウザで開く')
    a = ap.parse_args()
    materials, titles = load_build_data()
    slugs = list(materials) if a.all else a.slugs
    if not slugs:
        ap.error('事例を書くか --all を付ける。MATERIALS にある事例: ' + ', '.join(materials))
    outs = [make(s, materials, titles) for s in slugs]
    if a.open:
        for o in outs:
            subprocess.run(['orca', 'tab', 'create', '--url', pathlib.Path(o).as_uri(), '--worktree', 'path:' + ROOT])


HTML = r'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>切り抜き選び：__TITLE__</title>
<style>
*{box-sizing:border-box}
body{margin:0;font:14px/1.5 -apple-system,"Hiragino Sans",sans-serif;color:#222;background:#f4f3f0}
header{padding:10px 14px;background:#fff;border-bottom:1px solid #ddd;position:sticky;top:0;z-index:5}
header h1{font-size:15px;margin:0}
header p{margin:2px 0 0;font-size:12px;color:#777}
.thumbs{display:flex;gap:6px;overflow-x:auto;padding:8px 14px;background:#fff;border-bottom:1px solid #ddd}
.thumbs button{flex:0 0 auto;border:2px solid transparent;padding:0;background:none;position:relative;cursor:pointer}
.thumbs button.on{border-color:#c33}
.thumbs img{height:56px;display:block}
.thumbs b{position:absolute;left:2px;top:2px;background:rgba(0,0,0,.6);color:#fff;font-size:11px;padding:0 4px;border-radius:2px}
.thumbs i{position:absolute;right:2px;bottom:2px;background:#c33;color:#fff;font-size:11px;font-style:normal;padding:0 4px;border-radius:8px}
main>section{min-width:0}
main{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:14px;padding:14px}
@media (max-width:860px){main{grid-template-columns:1fr;padding:8px}}
.stage-wrap{background:#fff;padding:8px;border:1px solid #ddd}
.bar label{flex:1 1 200px}
.bar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:8px;font-size:13px}
.bar button,.list button,.out button{font:inherit;padding:6px 10px;border:1px solid #bbb;background:#fafafa;border-radius:4px;cursor:pointer}
.bar button.primary,.out button.primary{background:#222;color:#fff;border-color:#222}
.stage{position:relative;touch-action:none;user-select:none;-webkit-user-select:none;line-height:0}
.stage img{width:100%;display:block;pointer-events:none}
.box{position:absolute;border:2px solid rgba(255,255,255,.9);outline:1px solid rgba(0,0,0,.6);background:rgba(255,255,255,.08);cursor:move}
.box.sel{border-color:#ff3b30;outline-color:#fff;background:rgba(255,59,48,.08)}
.box .lb{position:absolute;left:0;top:-20px;font-size:11px;line-height:18px;background:rgba(0,0,0,.7);color:#fff;padding:0 5px;white-space:nowrap;pointer-events:none}
.box.sel .lb{background:#ff3b30}
.h{position:absolute;width:22px;height:22px;background:#fff;border:2px solid #ff3b30;border-radius:50%;display:none}
.box.sel .h{display:block}
.h.nw{left:-12px;top:-12px;cursor:nwse-resize}.h.ne{right:-12px;top:-12px;cursor:nesw-resize}
.h.sw{left:-12px;bottom:-12px;cursor:nesw-resize}.h.se{right:-12px;bottom:-12px;cursor:nwse-resize}
.hint{font-size:12px;color:#777;margin-top:6px;line-height:1.5}
.list{display:flex;flex-direction:column;gap:8px}
.item{background:#fff;border:1px solid #ddd;padding:8px;display:grid;grid-template-columns:96px minmax(0,1fr);gap:8px}
.item.sel{border-color:#ff3b30;box-shadow:0 0 0 1px #ff3b30}
.item canvas{width:96px;height:64px;background:#eee;cursor:pointer}
.item label{display:block;font-size:11px;color:#888}
.item input{width:100%;font:inherit;font-size:16px;padding:3px 5px;border:1px solid #ccc;border-radius:3px}
.item .row{display:flex;gap:4px;flex-wrap:wrap;margin-top:6px;align-items:center}
.item .row button{padding:3px 8px;font-size:12px}
.item .ph{font-size:12px;color:#555}
.out{background:#fff;border:1px solid #ddd;padding:8px;margin:0 14px 30px}
@media (max-width:860px){.out{margin:0 8px 30px}}
.out textarea{width:100%;height:220px;font:12px/1.5 Menlo,monospace;margin-top:6px}
.msg{color:#2a7;font-size:13px;margin-left:6px}
</style></head><body>
<header><h1>切り抜き選び：__TITLE__</h1>
<p>写真を選ぶ → 写真の上をドラッグして枠を描く（枠を押すと選択、中をドラッグで移動、角の丸で大きさ）→ 部位・素材名を書く → いちばん下の文字をコピーして渡す</p></header>
<div class="thumbs" id="thumbs"></div>
<main>
 <section class="stage-wrap">
  <div class="bar">
   <span id="phname"></span>
   <label><input type="checkbox" id="lock" checked> 3:2で固定（HPの素材の写真は3:2で出る）</label>
   <button id="del">選んだ枠を消す</button>
  </div>
  <div class="stage" id="stage"><img id="img" alt=""></div>
  <div class="hint">枠の外をドラッグすると新しい枠ができます。スマホでは指でなぞる。消した枠は戻せないので、迷ったら「最初に戻す」（下）。書いた内容はこのブラウザに自動で残ります。</div>
 </section>
 <section><div class="list" id="list"></div></section>
</main>
<div class="out">
 <div><button class="primary" id="copy">コピー</button><span class="msg" id="msg"></span>
 <button id="reset" style="float:right">最初に戻す（build.pyの今の形）</button></div>
 <textarea id="txt" readonly></textarea>
 <div class="hint">これを build.py の MATERIALS の、この事例の所へ貼り替えます（Claudeに貼って「これで直して」でも可）。</div>
</div>
<script>
const D = __DATA__;
const KEY = 'crop_picker:' + D.slug;
const photos = D.photos, byNum = {};
photos.forEach(p => byNum[p.num] = p);
let boxes = JSON.parse(JSON.stringify(D.boxes));
try { const s = JSON.parse(localStorage.getItem(KEY) || 'null'); if (s && Array.isArray(s.boxes)) boxes = s.boxes; } catch (e) {}
let cur = boxes.length ? boxes[0].photo : photos[0].num;
let sel = boxes.length ? 0 : -1;
const imgs = {};
photos.forEach(p => { const im = new Image(); im.src = p.src; imgs[p.num] = im; im.onload = () => renderList(); });
const $ = id => document.getElementById(id);
const stage = $('stage'), img = $('img');
const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
const r4 = v => Math.round(v * 10000) / 10000;

function save() { try { localStorage.setItem(KEY, JSON.stringify({boxes})); } catch (e) {} }
function esc(s) { return String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])); }

function renderThumbs() {
  $('thumbs').innerHTML = '';
  photos.forEach(p => {
    const b = document.createElement('button');
    const n = boxes.filter(x => x.photo === p.num).length;
    b.className = p.num === cur ? 'on' : '';
    b.innerHTML = `<img src="${p.src}" alt=""><b>${p.num}</b>` + (n ? `<i>${n}</i>` : '');
    b.onclick = () => { cur = p.num; if (sel >= 0 && boxes[sel].photo !== cur) sel = -1; renderAll(); };
    $('thumbs').appendChild(b);
  });
}
function renderStage() {
  const p = byNum[cur];
  if (img.dataset.num !== cur) { img.src = p.src; img.dataset.num = cur; }
  $('phname').textContent = '写真 ' + p.num;
  stage.querySelectorAll('.box').forEach(e => e.remove());
  boxes.forEach((b, i) => {
    if (b.photo !== cur) return;
    const e = document.createElement('div');
    e.className = 'box' + (i === sel ? ' sel' : '');
    const [l, t, r, bt] = b.crop;
    e.style.left = l * 100 + '%'; e.style.top = t * 100 + '%';
    e.style.width = (r - l) * 100 + '%'; e.style.height = (bt - t) * 100 + '%';
    e.dataset.i = i;
    e.innerHTML = `<span class="lb">${i + 1}. ${esc(b.part || '（部位）')}</span>` +
      ['nw','ne','sw','se'].map(h => `<span class="h ${h}" data-h="${h}"></span>`).join('');
    stage.appendChild(e);
  });
}
function drawPrev(cv, b) {
  const im = imgs[b.photo]; if (!im || !im.complete || !im.naturalWidth) return;
  const W = im.naturalWidth, H = im.naturalHeight, [l, t, r, bt] = b.crop;
  const ctx = cv.getContext('2d'); cv.width = 192; cv.height = 128;
  ctx.fillStyle = '#eee'; ctx.fillRect(0, 0, 192, 128);
  const sw = (r - l) * W, sh = (bt - t) * H; if (sw < 1 || sh < 1) return;
  // HPと同じく3:2で中央を切って見せる
  const s = Math.max(192 / sw, 128 / sh), dw = sw * s, dh = sh * s;
  ctx.drawImage(im, l * W, t * H, sw, sh, (192 - dw) / 2, (128 - dh) / 2, dw, dh);
}
function renderList() {
  const L = $('list'); L.innerHTML = '';
  if (!boxes.length) L.innerHTML = '<div class="hint">まだ枠がありません。写真の上をドラッグして描いてください。</div>';
  boxes.forEach((b, i) => {
    const d = document.createElement('div');
    d.className = 'item' + (i === sel ? ' sel' : '');
    d.innerHTML = `<div><canvas></canvas><div class="ph">${i + 1}. 写真 ${b.photo}</div></div>
      <div><label>部位<input data-k="part" value="${esc(b.part)}"></label>
      <label>素材名（見積・仕上表の言葉どおり）<input data-k="name" value="${esc(b.name)}"></label>
      <label>仕上げ<input data-k="finish" value="${esc(b.finish)}"></label>
      <div class="row"><button data-a="up">↑</button><button data-a="down">↓</button><button data-a="del">消す</button></div></div>`;
    drawPrev(d.querySelector('canvas'), b);
    d.querySelector('canvas').onclick = () => { sel = i; cur = b.photo; renderAll(); stage.scrollIntoView({behavior:'smooth', block:'nearest'}); };
    d.querySelectorAll('input').forEach(inp => {
      inp.onfocus = () => { if (sel !== i || cur !== b.photo) { sel = i; cur = b.photo; renderThumbs(); renderStage(); markSel(); } };
      inp.oninput = () => { b[inp.dataset.k] = inp.value; save(); renderOut(); if (inp.dataset.k === 'part') renderStage(); };
    });
    d.querySelectorAll('button').forEach(bt => bt.onclick = () => {
      const a = bt.dataset.a;
      if (a === 'del') { if (!confirm(`${i + 1}. ${b.part || ''} ${b.name || ''} の枠を消しますか`)) return; boxes.splice(i, 1); sel = -1; }
      else { const j = a === 'up' ? i - 1 : i + 1; if (j < 0 || j >= boxes.length) return; [boxes[i], boxes[j]] = [boxes[j], boxes[i]]; sel = j; }
      save(); renderAll();
    });
    L.appendChild(d);
  });
}
function markSel() { document.querySelectorAll('.item').forEach((e, i) => e.classList.toggle('sel', i === sel)); }
function pyStr(s) { return "'" + String(s).replace(/\\/g, '\\\\').replace(/'/g, "\\'") + "'"; }
function renderOut() {
  const f = v => r4(v).toFixed(4);
  const lines = [` '${D.slug}': [`];
  boxes.forEach(b => {
    lines.push(`  {'part': ${pyStr(b.part)}, 'name': ${pyStr(b.name)}, 'finish': ${pyStr(b.finish)}, 'photo': ${pyStr(b.photo)}, 'crop': (${b.crop.map(f).join(', ')})},`);
  });
  lines.push(' ],');
  $('txt').value = lines.join('\n');
}
function renderAll() { renderThumbs(); renderStage(); renderList(); renderOut(); }

// ---- ドラッグ ----
let drag = null;
function pt(ev) { const r = stage.getBoundingClientRect(); return [clamp((ev.clientX - r.left) / r.width, 0, 1), clamp((ev.clientY - r.top) / r.height, 0, 1)]; }
// 3:2固定のとき、割合の上での高さ/幅 の比（写真の縦横比を考える）
function ratio() { const p = byNum[cur]; return (p.w / p.h) / 1.5; }
stage.addEventListener('pointerdown', ev => {
  if (ev.button > 0) return;
  ev.preventDefault();
  const [x, y] = pt(ev);
  const h = ev.target.dataset.h, be = ev.target.closest('.box');
  if (be) {
    sel = +be.dataset.i;
    const b = boxes[sel];
    drag = h ? {mode: 'resize', h, b, start: b.crop.slice()} : {mode: 'move', b, x0: x, y0: y, start: b.crop.slice()};
    renderStage(); markSel();
  } else {
    const b = {photo: cur, part: '', name: '', finish: '', crop: [x, y, x, y]};
    drag = {mode: 'new', b, x0: x, y0: y};
  }
  try { stage.setPointerCapture(ev.pointerId); } catch (e) {}
});
stage.addEventListener('pointermove', ev => {
  if (!drag) return;
  const [x, y] = pt(ev), b = drag.b, lock = $('lock').checked, k = ratio();
  if (drag.mode === 'move') {
    const [l, t, r, bt] = drag.start, w = r - l, hh = bt - t;
    const nl = clamp(l + x - drag.x0, 0, 1 - w), nt = clamp(t + y - drag.y0, 0, 1 - hh);
    b.crop = [nl, nt, nl + w, nt + hh];
  } else {
    let ax, ay; // 動かない角
    if (drag.mode === 'new') { ax = drag.x0; ay = drag.y0; }
    else { const [l, t, r, bt] = drag.start; ax = drag.h.includes('w') ? r : l; ay = drag.h.includes('n') ? bt : t; }
    let dx = x - ax, dy = y - ay;
    if (lock) {
      // 高さ = 幅 × k（割合）。大きい方の動きに合わせる
      const w = Math.max(Math.abs(dx), Math.abs(dy) / k);
      let ww = w, hh = w * k;
      const maxW = dx < 0 ? ax : 1 - ax, maxH = dy < 0 ? ay : 1 - ay;
      const s = Math.min(1, maxW / ww || 1, maxH / hh || 1); ww *= s; hh *= s;
      dx = (dx < 0 ? -1 : 1) * ww; dy = (dy < 0 ? -1 : 1) * hh;
    }
    const x2 = clamp(ax + dx, 0, 1), y2 = clamp(ay + dy, 0, 1);
    b.crop = [Math.min(ax, x2), Math.min(ay, y2), Math.max(ax, x2), Math.max(ay, y2)];
    if (drag.mode === 'new' && !drag.added && (b.crop[2] - b.crop[0] > 0.01 || b.crop[3] - b.crop[1] > 0.01)) {
      boxes.push(b); sel = boxes.length - 1; drag.added = true;
    }
  }
  renderStage();
});
function endDrag() {
  if (!drag) return;
  const d = drag; drag = null;
  if (d.mode === 'new' && !d.added) { sel = -1; renderStage(); markSel(); return; }
  d.b.crop = d.b.crop.map(r4);
  save(); renderAll();
  if (d.mode === 'new') { const ins = document.querySelectorAll('.item')[sel]; if (ins && matchMedia('(min-width:861px)').matches) ins.querySelector('input').focus(); }
}
stage.addEventListener('pointerup', endDrag);
stage.addEventListener('pointercancel', endDrag);

$('del').onclick = () => { if (sel < 0) return; if (!confirm('選んだ枠を消しますか')) return; boxes.splice(sel, 1); sel = -1; save(); renderAll(); };
$('reset').onclick = () => { if (!confirm('build.pyの今の形に戻します。ここで直した内容は消えます')) return; boxes = JSON.parse(JSON.stringify(D.boxes)); sel = boxes.length ? 0 : -1; if (boxes.length) cur = boxes[0].photo; save(); renderAll(); };
$('copy').onclick = async () => {
  const t = $('txt'); let ok = false;
  try { await navigator.clipboard.writeText(t.value); ok = true; } catch (e) {}
  if (!ok) { t.removeAttribute('readonly'); t.focus(); t.select(); try { ok = document.execCommand('copy'); } catch (e) {} t.setAttribute('readonly', ''); }
  $('msg').textContent = ok ? 'コピーしました' : 'コピーできませんでした。下の欄を長押し／全選択して写してください';
  setTimeout(() => $('msg').textContent = '', 4000);
};
$('txt').onfocus = () => $('txt').select();
renderAll();
</script></body></html>
'''

if __name__ == '__main__':
    main()
