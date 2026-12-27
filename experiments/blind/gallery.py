"""Generate an offline viewer from the saved blind-planes-v1 seven-face hits.

python -B -m experiments.blind.gallery source.json [gallery.html]
Only the saved face cycles and exact plane intersections determine the mesh.
"""

import argparse
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path

from experiments.blind.verify import arrangement, check


def turn(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1]) - (b[1]-a[1])*(c[0]-a[0])


def triangles(cycle, points, normal):
    """Clip ears in an injective coordinate projection, checking exact area."""
    omit = max(range(3), key=lambda k: abs(normal[k]))
    xy = {i: tuple(v for k, v in enumerate(points[i]) if k != omit) for i in cycle}

    def det(a, b, c):
        return turn(xy[a], xy[b], xy[c])

    area = sum(det(cycle[0], a, b) for a, b in zip(cycle, cycle[1:]))
    if not area:
        raise ValueError("zero face area")
    sign = 1 if area > 0 else -1
    ring = list(cycle)
    result = []
    while len(ring) > 3:
        for i, b in enumerate(ring):
            a, c = ring[i-1], ring[(i+1) % len(ring)]
            if sign * det(a, b, c) <= 0:
                continue
            if any(min(sign * det(x, y, d) for x, y in ((a, b), (b, c), (c, a))) >= 0
                   for d in ring if d not in (a, b, c)):
                continue
            result.append([a, b, c])
            ring.pop(i)
            break
        else:
            raise ValueError("failed to triangulate face")
    result.append(ring)
    if any(sign * det(*t) <= 0 for t in result) or sum(det(*t) for t in result) != area:
        raise ValueError("invalid face triangulation")
    return result


def mesh(hit):
    planes = hit["planes"]
    faces = [hit["faces"][str(i)] for i in range(len(planes))]
    labels = sorted({v for cycle in faces for v in cycle})
    intersections = arrangement(planes)
    points = []
    for label in labels:
        xyz, w = intersections[label]
        points.append([Fraction(x, w) for x in xyz])
    cycles = [[labels.index(v) for v in cycle] for cycle in faces]
    pieces = [[f, *t] for f, cycle in enumerate(cycles)
              for t in triangles(cycle, points, planes[f][:3])]
    edges = Counter(tuple(sorted((t[i], t[i-1]))) for _, *t in pieces for i in range(3))
    if set(edges.values()) != {2} or len(points) - len(edges) + len(pieces) != 0:
        raise ValueError("unexpected topology of the triangulation")
    return dict(id=hit["trial"], planes=planes, labels=labels, faces=cycles,
                points=[[float(c) for c in point] for point in points], triangles=pieces)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("output", nargs="?", type=Path)
    args = parser.parse_args()
    report = json.loads(args.report.read_text(encoding="utf-8"))
    stats = check(report)
    if report["faces"] != 7 or not report["hits"] or set(map(int, stats["byGenus"])) != {1}:
        raise ValueError("expected seven-face torus embeddings")
    models = [mesh(h) for h in report["hits"]]
    payload = json.dumps(models, separators=(",", ":"), allow_nan=False)
    page = HTML.replace("@@MODELS@@", payload).replace("@@SEED@@", str(report["seed"]))
    if len(page.encode()) >= 512 * 1024:
        raise ValueError("report exceeds the viewer size limit")
    output = args.output or args.report.with_name("gallery.html")
    if output.resolve() == args.report.resolve():
        raise ValueError("output must differ from the input report")
    output.write_text(page, encoding="utf-8", newline="\n")
    print(output, len(models), "models,", sum(len(m["triangles"]) for m in models), "triangles")


HTML = r'''<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Семь случайных плоскостей · Галерея</title>
<style>
*{box-sizing:border-box}
body{margin:0;color:var(--foreground,#172f3d);background:var(--background,#fff);font:14px/1.45 var(--font-sans,"Segoe UI",sans-serif);font-variant-numeric:tabular-nums;--line:var(--border,#d6e1df);--muted-text:var(--muted-foreground,#526a78)}
nav,header,footer,.row,#legend{display:flex;align-items:center;gap:6px;flex-wrap:wrap}
nav,header,footer{justify-content:space-between}
button,select{cursor:pointer;font-family:inherit;font-size:13px;font-weight:550;line-height:1.2;min-height:32px;border:1px solid var(--line);border-radius:var(--radius,8px);color:inherit;background:var(--background,#fff);padding:5px 10px}
button:hover,select:hover{background:var(--accent,#eaf2ef);color:var(--accent-foreground,#172f3d)}
button[aria-pressed=true]{background:var(--primary,#143a40);color:var(--primary-foreground,#fff);border-color:transparent}
button:focus-visible,select:focus-visible,summary:focus-visible,canvas:focus-visible{outline:2px solid var(--ring,#2687ae);outline-offset:1px}
small,.prompt,summary{color:var(--muted-text);font-size:12px}
#position{min-width:57px;text-align:center}
.arrow{font-size:18px;padding:3px 10px}
nav{margin:3px 0 11px}
#view{position:relative;background:radial-gradient(circle,color-mix(in srgb,var(--muted-foreground,#627474) 15%,transparent) .8px,transparent 1px) 0 0/19px 19px,var(--muted,#f3f6f5);border-radius:var(--radius,12px);padding:16px}
canvas{display:block;width:100%;height:clamp(245px,44vw,342px);cursor:grab;touch-action:none;user-select:none;outline-offset:0}
canvas:active{cursor:grabbing}
header{margin-bottom:3px}
#id{font-weight:650;font-size:15px}
footer{margin-top:5px}
#legend button{display:inline-flex;gap:5px;align-items:center;padding:4px 7px;font-size:12px;min-height:29px}
#legend i{width:11px;height:11px;border-radius:3px;box-shadow:inset 0 0 0 1px #0001}
#legend{margin:10px 0;gap:5px}
#legend small{margin-right:3px}
#reset{font-weight:500}input{accent-color:var(--primary,#12695e);width:92px;margin:0}
summary{cursor:pointer;font-weight:600;line-height:2}
details{border-top:1px solid var(--line);padding-top:6px}
#equations{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,255px),1fr));gap:5px 12px;margin:6px 0}
#equations button{display:flex;align-items:center;gap:8px;font:13px var(--font-mono,Consolas,monospace);text-align:left}
#equations i{height:12px;width:12px;border-radius:3px;display:inline-block}
p{margin:5px 0}
@media(max-width:520px){nav{gap:7px}.row{gap:5px}button,select{padding:5px 8px}#view{padding:16px}#legend button{padding:4px 7px}footer{gap:8px}#legend small{width:100%}#id{font-size:14px}canvas{height:230px}.prompt{font-size:11.5px}}
</style>
<style>
#language{display:inline-flex;align-items:center;justify-content:center;align-self:center;flex:none;white-space:nowrap;line-height:1.35;font:600 13px/1.35 system-ui,sans-serif;color:inherit;text-decoration:none;border:1px solid #879ba688;border-radius:20px;padding:7px 12px;background:transparent;cursor:pointer}
#language:hover,#language:focus-visible{background:#668f9c18;border-color:currentColor}
@media print{#language{display:none}}
</style>

<nav>
 <div class="row"><button id="prev" class="arrow" aria-label="Предыдущая модель">←</button><select id="models" aria-label="Номер попытки"></select><button id="next" class="arrow" aria-label="Следующая модель">→</button><small id="position"></small></div>
 <div class="row"><button id="first"></button><button id="best">Обзорный пример</button></div>
</nav>
<div id="view">
 <header><span id="id"></span><small>7 граней · 21 ребро · 14 вершин</small><a id="language" href="?lang=ru" lang="ru" hreflang="ru">Русский</a></header>
 <canvas id="canvas" tabindex="0" aria-label="Поверните многогранник мышью, пальцем или клавишами со стрелками"></canvas>
 <footer><span class="prompt">Перетащите для вращения</span><div class="row"><small>Масштаб</small><input type="range" min="60" max="300" step="5" value="100" id="zoom" aria-label="Масштаб"><button id="reset">Сбросить</button></div></footer>
</div>
<div id="legend"><small>Показать грань</small><button id="all">Все</button></div>
<details><summary>Точные уравнения плоскостей</summary>
 <div id="equations"></div>
 <small id="incidence"></small>
 <p><small>Синие, зелёные и тёплые оттенки различают грани. Координаты вершин получены пересечением троек плоскостей. Масштаб одинаков по всем осям. Ортографическая проекция. Seed @@SEED@@.</small></p>
</details>
<script id="english-text" type="application/json">
{
  "Семь случайных плоскостей · Галерея": "Seven random planes · Gallery",
  "Предыдущая модель": "Previous model",
  "Номер попытки": "Trial number",
  "Следующая модель": "Next model",
  "Обзорный пример": "Overview",
  "7 граней · 21 ребро · 14 вершин": "7 faces · 21 edges · 14 vertices",
  "Поверните многогранник мышью, пальцем или клавишами со стрелками": "Rotate the polyhedron with the mouse, touch or arrow keys",
  "Перетащите для вращения": "Drag to rotate",
  "Масштаб": "Zoom",
  "Сбросить": "Reset",
  "Показать грань": "Show face",
  "Все": "All",
  "Точные уравнения плоскостей": "Exact plane equations",
  "Синие, зелёные и тёплые оттенки различают грани. Координаты вершин получены пересечением троек плоскостей. Масштаб одинаков по всем осям. Ортографическая проекция. Seed @@SEED@@.": "Cool and warm colors distinguish faces. Vertices come from triple intersections of planes. The orthographic projection uses the same scale along each axis. Seed @@SEED@@.",
  "Выберите грань, чтобы увидеть её отдельно.": "Select a face to see it in isolation.",
  "Грань": "Face",
  "Попытка №": "Trial",
  "из": "of",
  "Первая · №": "First · No."
}
</script>
<script>
// Embedded verbatim in the offline pages by tools/localization.py.
const szLocale = (() => {
  const page = new URL(location.href);
  const en = page.searchParams.get("lang") !== "ru";
  document.documentElement.lang = en ? "en" : "ru";
  const words = JSON.parse(document.getElementById("english-text").textContent);
  function t(s) {
    if (!en) return s;
    const key = s.trim();
    if (Object.hasOwn(words, key)) return s.replace(key, () => words[key]);
    if (/^[\d\s,–%]+%$/.test(key)) return s.replace(/(\d),(\d)/g, "$1.$2");
    return s;
  }
  function translate(root) {
    const texts = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    while (texts.nextNode()) {
      const node = texts.currentNode;
      if (node.parentElement?.matches("script,style,noscript")) continue;
      const translated = t(node.data);
      if (translated !== node.data) node.data = translated;
    }
    for (const el of root.querySelectorAll("[aria-label],[title],[placeholder],[alt]")) {
      for (const attr of ["aria-label","title","placeholder","alt"]) {
        if (el.hasAttribute(attr)) el.setAttribute(attr, t(el.getAttribute(attr)));
      }
    }
    for (const template of root.querySelectorAll("template")) translate(template.content);
  }
  if (en) translate(document);
  const toggle = document.getElementById("language");
  toggle.textContent = en ? "Русский" : "English";
  toggle.lang = toggle.hreflang = en ? "ru" : "en";
  function updateLink() {
    const target = new URL(location.href);
    target.searchParams.set("lang", toggle.hreflang);
    toggle.href = target.href;
  }
  updateLink();
  addEventListener("hashchange", updateLink);
  // Some viewers change the fragment with history.replaceState.
  toggle.addEventListener("click", updateLink);
  function target(path) {
    if (!path || /^(?:[a-z]+:|#|\/)/i.test(path)) return path;
    if (/\.html(?:#|$)/.test(path)) {
      return en ? path : path.replace(/\.html(?=#|$)/, ".html?lang=ru");
    }
    if (!en) {
      if (/^(research-overview|blind-results|generator-results)\.md$/.test(path)) return path.replace(".md", ".ru.md");
      return path.replace(/^\.\.\/README\.md$/, "../README.ru.md");
    }
    if (/^\.\.\/experiments\/.*\/README\.md$/.test(path)) return path.replace(/\.md$/, ".en.md");
    if (/^(?:\d\d-|publications\/|blind\.md|blind-gpu\.md|search-(?:profiles|rules)\.md|reproduce\.md|history\.md)/.test(path)) return "en/" + path;
    return path;
  }
  for (const link of document.querySelectorAll("a[href]:not(#language)")) {
    const href = link.getAttribute("href");
    if (target(href) !== href) link.setAttribute("href", target(href));
  }
  return {en, t, target, region: en ? "en-US" : "ru-RU", decimal: en ? "." : ","};
})();
</script>
<script>
'use strict';
const models=@@MODELS@@;
const $=id=>document.getElementById(id),canvas=$('canvas'),ctx=canvas.getContext('2d');
const palette=['#199a91','#e39a3f','#547dcc','#bc5896','#6db766','#e26b48','#8371c6'];
const rgb=palette.map(s=>s.slice(1).match(/../g).map(c=>parseInt(c,16)));
const dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];
const unit=a=>{const d=Math.hypot(...a);return a.map(x=>x/d)};
const spin=(a,b,t)=>a.map((v,k)=>v*Math.cos(t)+b[k]*Math.sin(t));
const coords=(q,m)=>q.map(p=>m.map(a=>dot(p,a)));
function bounds(q){
 let x=Infinity,y=Infinity,r=-Infinity,b=-Infinity;
 for(const p of q){x=Math.min(x,p[0]);y=Math.min(y,p[1]);r=Math.max(r,p[0]);b=Math.max(b,p[1])}
 return [(r+x)/2,(b+y)/2,r-x,b-y];
}
function project(points,m,w,h,scale){
 const q=coords(points,m),[x,y,dx,dy]=bounds(q),k=scale*Math.min(w/dx,h/dy);
 return q.map(p=>[(p[0]-x)*k+w/2,h/2-(p[1]-y)*k,p[2]*k]);
}
// The same orthographic projection and triangle coverage serve both the
// camera search and the displayed mesh. The latter also resolves depth.
function raster(model,q,w,h,owner,z,only){
 owner.fill(-1);if(z)z.fill(-Infinity);
 for(const [f,i,j,k] of model.triangles){
  if(only>=0&&f!==only)continue;
  const [x,y,a]=q[i],[X,Y,b]=q[j],[U,V,c]=q[k];
  const l=Math.max(0,Math.ceil(Math.min(x,X,U))),r=Math.min(w-1,Math.floor(Math.max(x,X,U)));
  const t=Math.max(0,Math.ceil(Math.min(y,Y,V))),d=Math.min(h-1,Math.floor(Math.max(y,Y,V)));
  const ux=X-x,uy=Y-y,vx=U-x,vy=V-y,det=ux*vy-uy*vx;
  if(Math.abs(det)<1e-12)continue;
  const sx=vy/det,sy=-vx/det,tx=-uy/det,ty=ux/det;
  for(let row=t;row<=d;row++){
   let u=(l-x)*sx+(row-y)*sy,v=(l-x)*tx+(row-y)*ty;
   for(let col=l,index=row*w+l;col<=r;col++,index++,u+=sx,v+=tx){
    if(u< -1e-9||v< -1e-9||u+v>1.000000001)continue;
    if(z){
     const depth=a+u*(b-a)+v*(c-a);
     if(depth<=z[index])continue;
     z[index]=depth;
    }
    owner[index]=f;
   }
  }
 }
}
function camera(model){
 if(model.camera)return model.camera;
 const w=100,h=72,N=w*h,owner=new Int8Array(N),todo=new Int32Array(N);
 let best=-Infinity,winner;
 // Sample view directions without any assumptions about gluing or symmetry.
 // Match the projected diameter to the long side of the display, then find
 // the enclosed background by flood fill. Prefer a wide, visible tunnel.
 for(let i=0;i<164;i++){
  const z=(i+.5)/164,r=Math.sqrt(1-z*z),phi=i*2.3999632297;
  const axis=[r*Math.cos(phi),r*Math.sin(phi),z];
  let x=unit(cross([0,0,1],axis)),y=cross(axis,x);
  const pts=coords(model.points,[x,y]);
  let diam=0,angle=0;
  for(const a of pts)for(const b of pts){
   const dx=a[0]-b[0],dy=a[1]-b[1],dd=dx*dx+dy*dy;
   if(dd>diam){diam=dd;angle=Math.atan2(dy,dx)-.18}
  }
  const m=[spin(x,y,angle),spin(y,x,-angle),axis];
  const q=project(model.points,m,w,h,.89);
  raster(model,q,w,h,owner,null,-1);
  let length=1,solid=0;todo[0]=0;owner[0]=-2;
  for(let j=0;j<length;j++){
   const k=todo[j],col=k%w;
   if(col>0&&owner[k-1]===-1){todo[length++]=k-1;owner[k-1]=-2}
   if(col<w-1&&owner[k+1]===-1){todo[length++]=k+1;owner[k+1]=-2}
   if(k>=w&&owner[k-w]===-1){todo[length++]=k-w;owner[k-w]=-2}
   if(k<N-w&&owner[k+w]===-1){todo[length++]=k+w;owner[k+w]=-2}
  }
  let deep=0;
  for(let j=0;j<N;j++){
   if(owner[j]>=0)solid++;
   if(owner[j]===-1&&owner[j-1]===-1&&owner[j+1]===-1&&owner[j-w]===-1&&owner[j+w]===-1)deep++;
  }
  const hole=N-length-solid;
  const score=solid*.045+hole*.9+deep*2.5;
  if(score>best){best=score;winner=m}
 }
 model.score=best;
 return model.camera=winner;
}
let current,model,mat,face=-1,frame=0,image,owner,depth;
// The trial with the highest screen-space tunnel score in the first report.
const featured=Math.max(0,models.findIndex(m=>m.id===81748));
function draw(){
 frame=0;
 const ratio=Math.min(2.4,Math.max(1.7,devicePixelRatio),1400/canvas.clientWidth);
 const w=Math.round(canvas.clientWidth*ratio),h=Math.round(canvas.clientHeight*ratio);
 if(!w||!h)return;
 if(!image||w!==canvas.width||h!==canvas.height){
  canvas.width=w;canvas.height=h;image=ctx.createImageData(w,h);
  owner=new Int8Array(w*h);depth=new Float64Array(w*h);
 }
 const q=project(model.points,mat,w,h,.89*Number($('zoom').value)/100);
 raster(model,q,w,h,owner,depth,face);
 const shades=model.planes.map((p,f)=>{
  const normal=unit(p.slice(0,3)),side=dot(normal,mat[2])<0?-1:1;
  const light=side*(dot(normal,mat[2])*.63+dot(normal,mat[1])*.35-dot(normal,mat[0])*.25);
  return rgb[f].map(c=>Math.min(255,Math.round(c*(.76+.35*light)+12)));
 });
 const buf=image.data;
 buf.fill(0);
 for(let i=0;i<owner.length;i++){
  const f=owner[i];if(f<0)continue;
  const edge=owner[i-1]!==f||owner[i+1]!==f||owner[i-w]!==f||owner[i+w]!==f;
  const color=edge?[31,55,66]:shades[f],k=4*i;
  buf[k]=color[0];buf[k+1]=color[1];buf[k+2]=color[2];buf[k+3]=255;
 }
 ctx.putImageData(image,0,0);
}
function refresh(){if(!frame)frame=requestAnimationFrame(draw)}
function home(){mat=camera(model);$('zoom').value=100;refresh()}
function rotate(a,b){
 const [x,y,z]=mat,xx=spin(x,z,a),zz=spin(z,x,-a);
 mat=[xx,spin(y,zz,b),spin(zz,y,-b)];refresh();
}
function highlight(f){
 face=f;
 $('all').setAttribute('aria-pressed',face<0);
 document.querySelectorAll('[data-face]').forEach(b=>b.setAttribute('aria-pressed',+b.dataset.face===face));
 $('incidence').textContent=face<0?szLocale.t('Выберите грань, чтобы увидеть её отдельно.'):szLocale.t('Грань ')+face+' · '+model.faces[face].map(i=>model.labels[i]).join(' → ');
 refresh();
}
function equation(row){
 const lhs=row.slice(0,3).map((v,i)=>[v,'xyz'[i]]).filter(([v])=>v).map(([v,s],i)=>
  (v<0?(i?' − ':'−'):(i?' + ':''))+(Math.abs(v)===1?'':Math.abs(v))+s).join('');
 return lhs+' = '+String(row[3]).replace('-','−');
}
function pick(n){
 current=(n+models.length)%models.length;model=models[current];
 $('models').value=current;
 $('id').textContent=szLocale.t('Попытка № ')+model.id.toLocaleString(szLocale.region);
 $('position').textContent=(current+1)+szLocale.t(' из ')+models.length;
 $('equations').replaceChildren();
 model.planes.forEach((p,f)=>{
  const b=document.createElement('button');
  b.innerHTML='<i style="background:'+palette[f]+'"></i>'+f+' · '+equation(p);
  b.dataset.face=f;b.onclick=()=>highlight(face===f?-1:f);$('equations').append(b);
 });
 highlight(-1);home();
}
models.forEach((m,i)=>$('models').add(new Option('№ '+m.id.toLocaleString(szLocale.region),i)));
palette.forEach((c,f)=>{
 const b=document.createElement('button');b.innerHTML='<i style="background:'+c+'"></i>'+f;
 b.dataset.face=f;b.setAttribute('aria-label',szLocale.t('Показать грань ')+f);b.onclick=()=>highlight(face===f?-1:f);$('legend').append(b);
});
$('all').onclick=()=>highlight(-1);
$('models').onchange=e=>pick(+e.target.value);
$('first').textContent=szLocale.t('Первая · № ')+models[0].id;$('first').onclick=()=>pick(0);
$('best').onclick=()=>pick(featured);
$('next').onclick=()=>pick(current+1);$('prev').onclick=()=>pick(current-1);
$('zoom').oninput=refresh;
$('reset').onclick=()=>{highlight(-1);home()};
let drag=null;
canvas.onpointerdown=e=>{if(drag)return;drag=[e.pointerId,e.clientX,e.clientY];canvas.setPointerCapture(e.pointerId)};
canvas.onpointermove=e=>{
 if(!drag||drag[0]!==e.pointerId)return;
 rotate((e.clientX-drag[1])*.012,(drag[2]-e.clientY)*.012);
 drag=[e.pointerId,e.clientX,e.clientY];
};
canvas.onlostpointercapture=()=>drag=null;
canvas.onkeydown=e=>{
 const delta={ArrowUp:[0,.12],ArrowDown:[0,-.12],ArrowLeft:[-.12,0],ArrowRight:[.12,0]}[e.key];
 if(delta){e.preventDefault();rotate(...delta)}
};
new ResizeObserver(refresh).observe(canvas);
pick(featured);
</script>
</html>'''


if __name__ == "__main__":
    main()
