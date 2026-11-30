#!/usr/bin/env python3
"""Genera la app (dist/index.html, para publicar en Claude) y la portada del lanzador (../index.html).
Uso: python3 build.py "https://claude.ai/artifact/VXTytU2cRmpvqbZtV9JqTZ" """
import json, sys, os, html
D = os.path.dirname(os.path.abspath(__file__))
app_url = sys.argv[1] if len(sys.argv) > 1 else ''
cat = json.load(open(os.path.join(D, 'catalogo.json'), encoding='utf-8'))
ids = {s['id'] for s in cat}
malos = [(s['id'], x) for s in cat for x in s['x'] if x not in ids]
assert not malos, f'Confusiones con id inexistente: {malos}'
src = open(os.path.join(D, 'index.src.html'), encoding='utf-8').read()
src = src.replace('svg.call(d3.zoom().scaleExtent', 'const zm=d3.zoom().scaleExtent').replace(
    'g.selectAll("path").attr("stroke-width", 1 / k); }));',
    'g.selectAll("path").attr("stroke-width", 1 / k); });\n  svg.call(zm); svg.call(zm.transform, d3.zoomIdentity);')
assert 'svg.call(zm)' in src
src = src.replace('/*CATALOGO*/', json.dumps(cat, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')).replace('/*APP_URL*/', app_url)
os.makedirs(os.path.join(D, 'dist'), exist_ok=True)
open(os.path.join(D, 'dist', 'index.html'), 'w', encoding='utf-8').write(src)
# Portada del lanzador con las especies peligrosas
extra = ['amanita-proxima', 'amanita-pantherina', 'tricholoma-equestre', 'omphalotus-olearius', 'entoloma-sinuatum', 'inocybe-erubescens', 'clitocybe-dealbata', 'paxillus-involutus']
sel = [s for s in cat if s['e'] == 'mortal'] + [s for s in cat if s['id'] in extra]
pel = ''.join(f'<div class="m"><div><b>{html.escape(s["n"])}</b><span class="tag{" t" if s["e"] == "toxica" else ""}">{"Mortal" if s["e"] == "mortal" else "Tóxica"}</span></div><div>{html.escape(s["c"])}</div><div class="mute">{html.escape(s["k"])}</div></div>' for s in sel)
lan = open(os.path.join(D, 'launcher_index.src.html'), encoding='utf-8').read().replace('/*PELIGRO*/', pel)
open(os.path.join(D, '..', 'index.html'), 'w', encoding='utf-8').write(lan)
print('App:', os.path.join(D, 'dist', 'index.html'), len(src), 'bytes ·', len(cat), 'especies')
