#!/usr/bin/env python3
"""Z navrh.json sestaví index.html s přepínačem variant a scénářů. Formát popisuje SKILL.md.

Použití: sestav.py <složka s navrh.json>
Skončí chybou, když některá kombinace chybí a není v "nejde" s důvodem.
"""
import json
import re
import sys
from html import escape
from itertools import product
from pathlib import Path

STRANKA = """<!DOCTYPE html>
<html lang="cs"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Návrh: __NAZEV__</title><style>
:root{color-scheme:light dark;--bg:light-dark(#e9edec,#0b1112);--lista:light-dark(#fff,#172123);--ink:light-dark(#152022,#e8efee);--mut:light-dark(#566366,#a0b0b1);--line:light-dark(#cfd8d6,#2d3c3e);--pri:light-dark(#0d4a52,#7fd0cf);--on:light-dark(#fff,#0c2326)}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.4 system-ui,sans-serif}
header{position:sticky;top:0;z-index:1;background:var(--lista);border-bottom:1px solid var(--line);padding:12px 20px;max-height:60vh;overflow:auto}
h1{font-size:17px;margin:0 0 8px}h1 small{font-weight:400;color:var(--mut);margin-left:10px}
.osa{display:grid;grid-template-columns:84px minmax(0,1fr);gap:10px;align-items:baseline;margin:6px 0}.osa>span{color:var(--mut);font-size:13px}.osa>div{display:flex;flex-wrap:wrap;gap:6px}
button{font:inherit;font-size:14px;padding:5px 11px;border:1px solid var(--pri);border-radius:5px;background:none;color:var(--pri);cursor:pointer}button[aria-pressed=true]{background:var(--pri);color:var(--on)}button:focus-visible{outline:3px solid #ff8a66;outline-offset:2px}
#popis{margin:8px 0 0;color:var(--mut)}#popis:empty{display:none}
main{padding:20px}figure{margin:0 auto 26px;max-width:1160px}figcaption{margin:0 0 6px;font-weight:600}
iframe{display:block;width:100%;border:1px solid var(--line);border-radius:8px;background:light-dark(#fff,#111a1b)}.telefon figure{max-width:392px}
.nejde{padding:24px;border:1px dashed var(--line);border-radius:8px;color:var(--mut)}
@media(max-width:700px){.osa{grid-template-columns:1fr;gap:2px}main{padding:10px}header{position:static;max-height:none}}
</style></head><body><header><h1>__NAZEV__<small>__POPIS__</small></h1><div id="osy"></div><p id="popis"></p></header><main id="plocha"></main>
<script>
const N=__DATA__,vyber={},plocha=document.getElementById('plocha');let vse=false,telefon=false;
const nastav=h=>{const v=decodeURIComponent(h).split('.');N.osy.forEach((o,i)=>{vyber[o.k]=(o.hodnoty.find(x=>x.k==v[i])||o.hodnoty[0]).k})};
const tl=(text,zap,co)=>{const b=document.createElement('button');b.type='button';b.textContent=text;b.setAttribute('aria-pressed',zap);b.onclick=co;return b};
const radek=(n,tlacitka)=>{const d=document.createElement('div'),s=document.createElement('span'),t=document.createElement('div');d.className='osa';s.textContent=n;t.append(...tlacitka);d.append(s,t);return d};
function klice(){let l=[[]];N.osy.forEach((o,i)=>{const h=vse&&i?o.hodnoty.map(x=>x.k):[vyber[o.k]];l=l.flatMap(p=>h.map(k=>[...p,k]))});return l}
function obrazovka(k){
  const f=document.createElement('figure'),id=k.join('.');
  if(vse){const c=document.createElement('figcaption');c.textContent=k.slice(1).map((x,i)=>N.osy[i+1].hodnoty.find(h=>h.k==x).n).join(' · ');f.append(c)}
  if(!(id in N.obrazovky)){const d=document.createElement('div');d.className='nejde';d.textContent='Nemůže nastat: '+N.nejde[id];f.append(d);return f}
  const r=document.createElement('iframe');r.title=id;r.setAttribute('sandbox','allow-same-origin');
  r.srcdoc='<!DOCTYPE html><html lang="cs"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>'+N.styl+'</style></head><body>'+N.obrazovky[id]+'</body></html>';
  /* Výška podle obsahu; nejdřív malá, aby 100vh ve stylech aplikace výšku nenafouklo. */
  r.style.height='300px';r.onload=()=>{const vyska=()=>{const h=r.contentDocument.documentElement.scrollHeight+2;if(Math.abs(h-r.offsetHeight)>4)r.style.height=h+'px'};vyska();new ResizeObserver(vyska).observe(r.contentDocument.body)};
  f.append(r);return f}
function kresli(){
  const osy=document.getElementById('osy');
  osy.replaceChildren(...N.osy.map((o,i)=>radek(o.n,o.hodnoty.map(x=>tl(i?x.n:x.k+' · '+x.n,(!vse||!i)&&vyber[o.k]==x.k,()=>{vyber[o.k]=x.k;if(i)vse=false;kresli()})))),
    radek('Zobrazení',[tl('Všechny scénáře pod sebou',vse,()=>{vse=!vse;kresli()}),tl('Šířka telefonu',telefon,()=>{telefon=!telefon;kresli()})]));
  document.getElementById('popis').textContent=N.osy.map(o=>o.hodnoty.find(x=>x.k==vyber[o.k]).popis).filter((p,i)=>p&&(!vse||!i)).join(' ');
  plocha.className=telefon?'telefon':'';plocha.replaceChildren(...klice().map(obrazovka));
  history.replaceState(null,'','#'+N.osy.map(o=>vyber[o.k]).join('.'))}
addEventListener('hashchange',()=>{nastav(location.hash.slice(1));kresli()});
nastav(location.hash.slice(1));kresli();
</script></body></html>
"""


def styl(cesta):
    t = cesta.read_text(encoding="utf-8")
    return "\n".join(re.findall(r"<style[^>]*>(.*?)</style>", t, re.S)) if cesta.suffix in (".html", ".htm") else t


def sestav(slozka):
    n = json.loads((slozka / "navrh.json").read_text(encoding="utf-8"))
    nejde, obr = n.get("nejde", {}), n["obrazovky"]
    for o in n["osy"]:
        klice = [h["k"] for h in o["hodnoty"]]
        if len(set(klice)) != len(klice) or any("." in k for k in klice):
            sys.exit(f"Osa {o['n']}: klíče musí být různé a bez tečky")
    komb = [".".join(x) for x in product(*[[h["k"] for h in o["hodnoty"]] for o in n["osy"]])]
    chybi = [k for k in komb if k not in obr and not nejde.get(k)]
    navic = [k for k in [*obr, *nejde] if k not in komb]
    if chybi or navic:
        sys.exit("\n".join([f"Chybí obrazovka (nebo důvod v nejde): {k}" for k in chybi] + [f"Klíč nesedí na osy: {k}" for k in navic]))
    hotove = {}
    for k, v in obr.items():
        h = v if isinstance(v, str) else (slozka / v["soubor"]).read_text(encoding="utf-8")
        # Odkazy v návrhu nikam nevedou, jinak by klik obrazovku nahradil chybou.
        hotove[k] = re.sub(r"""(<a\b[^>]*?\bhref=)("[^"]*"|'[^']*')""", r'\1"#"', h)
    data = {"osy": n["osy"], "obrazovky": hotove, "nejde": nejde,
            "styl": "\n".join([styl(slozka / c) for c in n.get("styl", [])] + [n.get("styl_navic", "")])}
    # "</" a "<!--" by uvnitř <script> ukončily nebo rozbily data.
    js = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    out = STRANKA.replace("__NAZEV__", escape(n["nazev"])).replace("__POPIS__", escape(n.get("popis", ""))).replace("__DATA__", js)
    (slozka / "index.html").write_text(out, encoding="utf-8")
    print(f"{slozka / 'index.html'}: {len(hotove)} obrazovek, {len(komb) - len(hotove)} nemůže nastat")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    sestav(Path(sys.argv[1]).expanduser().resolve())
