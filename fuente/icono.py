def svg(scale=1.0):
    t = f'translate({256*(1-scale)},{256*(1-scale)}) scale({scale})'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="512" height="512">
<defs>
 <radialGradient id="bg" cx="50%" cy="34%" r="75%"><stop offset="0" stop-color="#3d7d5c"/><stop offset=".55" stop-color="#22543d"/><stop offset="1" stop-color="#12301f"/></radialGradient>
 <radialGradient id="glow" cx="50%" cy="38%" r="48%"><stop offset="0" stop-color="#f6e7b0" stop-opacity=".35"/><stop offset="1" stop-color="#f6e7b0" stop-opacity="0"/></radialGradient>
 <linearGradient id="cap" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b8743f"/><stop offset=".6" stop-color="#8a4e26"/><stop offset="1" stop-color="#5e3216"/></linearGradient>
 <linearGradient id="cap2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#c98a52"/><stop offset="1" stop-color="#7a4520"/></linearGradient>
 <linearGradient id="stem" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fbf4e2"/><stop offset=".55" stop-color="#efe2c2"/><stop offset="1" stop-color="#cdb98c"/></linearGradient>
 <linearGradient id="pores" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#efe0a6"/><stop offset="1" stop-color="#d8c27a"/></linearGradient>
 <linearGradient id="moss" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5e9a45"/><stop offset="1" stop-color="#2f6230"/></linearGradient>
 <radialGradient id="shadow" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#0b1f13" stop-opacity=".55"/><stop offset="1" stop-color="#0b1f13" stop-opacity="0"/></radialGradient>
</defs>
<rect width="512" height="512" fill="url(#bg)"/>
<rect width="512" height="512" fill="url(#glow)"/>
<g transform="{t}">
 <!-- suelo de musgo -->
 <ellipse cx="256" cy="420" rx="190" ry="44" fill="url(#moss)"/>
 <ellipse cx="256" cy="408" rx="150" ry="22" fill="url(#shadow)"/>
 <!-- hoja de roble caída -->
 <g transform="rotate(-14 130 414)"><path d="M84 414 q46 -34 96 0 q-50 30 -96 0z" fill="#d9822b"/><path d="M84 414 h96" stroke="#9e5414" stroke-width="3" stroke-linecap="round"/><path d="M110 414 l-8 -10 M130 414 l-6 -12 M150 414 l-4 -10 M120 414 l-6 9 M142 414 l-4 9" stroke="#9e5414" stroke-width="2" stroke-linecap="round"/></g>
 <!-- seta pequeña detrás -->
 <path d="M346 404 c-4-30 -4-52 2-70 h28 c6 18 6 40 2 70z" fill="url(#stem)"/>
 <path d="M318 340 c0-40 30-62 58-62 s58 22 58 62 c-18 8-98 8-116 0z" fill="url(#cap2)"/>
 <path d="M320 340 c20 6 96 6 112 0 l-2 8 c-20 6-88 6-108 0z" fill="url(#pores)"/>
 <ellipse cx="358" cy="300" rx="16" ry="8" fill="#e0a56c" opacity=".55" transform="rotate(-20 358 300)"/>
 <!-- boleto principal: pie panzudo -->
 <path d="M206 412 c-26-30 -30-80 -12-122 c8-18 20-30 26-44 h72 c6 14 18 26 26 44 c18 42 14 92 -12 122 c-28 10 -72 10 -100 0z" fill="url(#stem)"/>
 <path d="M226 270 q30 8 60 0 M218 300 q38 10 76 0 M214 332 q42 10 84 0" stroke="#d6c39a" stroke-width="3" fill="none" opacity=".7" stroke-linecap="round"/>
 <!-- sombrero -->
 <path d="M96 238 c0-96 74-150 160-150 s160 54 160 150 c-36 18 -284 18 -320 0z" fill="url(#cap)"/>
 <path d="M100 236 c40 16 272 16 312 0 l-4 16 c-44 18 -260 18 -304 0z" fill="url(#pores)"/>
 <path d="M138 196 c6-50 48-82 96-90" stroke="#d99a62" stroke-width="16" fill="none" stroke-linecap="round" opacity=".55"/>
 <ellipse cx="190" cy="140" rx="34" ry="14" fill="#e6b07a" opacity=".45" transform="rotate(-28 190 140)"/>
 <!-- briznas de hierba -->
 <path d="M150 424 q-6-40 8-62 M166 426 q2-30 18-44 M352 426 q4-34 -8-56 M372 424 q10-28 28-36 M306 428 q-2-22 10-34" stroke="#7fbf5a" stroke-width="6" fill="none" stroke-linecap="round"/>
</g>
</svg>'''
open('icon.svg','w').write(svg(1.0)); open('icon-mask.svg','w').write(svg(0.78))
