"use strict";
const ru = document.documentElement.lang === "ru";
const byId = id => document.getElementById(id);
const canvas = document.querySelector("canvas");
const ctx = canvas.getContext("2d");
const labels = ru ? ["Силашши", "Мижаев V2", "Röst–Vígh"] : ["Szilassi", "Mizhaev V2", "Röst–Vígh"];
const paths = ["cmd/szilassi/view.html", "docs/mizhaev-handles.html", "docs/curvature-09-report.html"];
const local = path => path + (ru ? "?lang=ru" : "");
if (ru) {
  document.title = "Силашши · Многогранники с попарно соседними гранями";
  document.querySelectorAll("[data-ru]").forEach(node => node.textContent = node.dataset.ru);
  document.querySelectorAll("[data-local]").forEach(a => a.href = local(a.getAttribute("href")));
  document.querySelectorAll("[data-alt]").forEach(a => a.href = "https://github.com/ahnevskiy/szilassi/blob/master/" + a.dataset.alt);
  const a = byId("language");
  a.lang = a.hreflang = "en";
  a.href = "?lang=en";
  a.textContent = "English";
  canvas.setAttribute("aria-label", "Поворачивайте многогранник мышью, касанием или стрелками");
  for (const [id,label] of Object.entries({prev:"Предыдущая модель",next:"Следующая модель",reset:"Исходный вид",edges:"Показать каркас"})) {
    byId(id).title = label;
    byId(id).setAttribute("aria-label", label);
  }
}

// Reference models come from experiments/surfaces/models at build time.
const models = JSON.parse(byId("data").textContent);
const initial = [[1.14, -.19], [.57, .87], [.54, -.67]];
const palette = ["#f1ae56","#1e8c86","#79cfc1","#df7959","#4ab5a8","#135d69","#f3d183","#b96045"];
const ink = "#123641";
let current = 0, yaw, pitch, wire = false, frame = 0;
function project(vertices,w,h) {
  const c=Math.cos(yaw), s=Math.sin(yaw), a=Math.cos(pitch), b=Math.sin(pitch);
  const roll = current === 0 ? -.57 : 0;
  const points=vertices.map(([x,y,z]) => {
    const u=c*x-s*y, v=-(s*x+c*y)*b-z*a;
    return [u*Math.cos(roll)-v*Math.sin(roll), u*Math.sin(roll)+v*Math.cos(roll), (s*x+c*y)*a-z*b];
  });
  const bounds=[0,1,2].map(i => {
    const values=points.map(p=>p[i]);
    return [Math.min(...values),Math.max(...values)];
  });
  const scale=Math.min(w*.82/(bounds[0][1]-bounds[0][0]),h*.78/(bounds[1][1]-bounds[1][0]));
  return points.map(p=>p.map((v,i)=>(v-(bounds[i][0]+bounds[i][1])/2)*scale+[w/2,h*.51,0][i]));
}

// Orthographic scan conversion. Even-odd spans support concave polygons.
// Interpolate camera depth at each scan line, including across narrow openings.
function draw(){
  frame=0;
  const {vertices,faces}=models[current];
  const box=canvas.getBoundingClientRect();
  const dpi=Math.min(2.5,Math.max(1.7,devicePixelRatio));
  const w=Math.round(box.width*dpi), h=Math.round(box.height*dpi);
  if(!w || !h)return;
  if(canvas.width!==w || canvas.height!==h){canvas.width=w;canvas.height=h}
  ctx.clearRect(0,0,w,h);
  const pts=project(vertices,w,h);
  const depth = new Float32Array(w*h).fill(-Infinity);
  const pixels=ctx.createImageData(w,h);
  const edges=new Map();
  faces.forEach((face,fi)=>{
    const sides=face.map((id,j)=>{
      const next=face[(j+1)%face.length];
      const edge=[pts[id],pts[next]];
      edges.set(Math.min(id,next)*vertices.length+Math.max(id,next),edge);
      return edge;
    });
    if(wire)return;
    const rgb=palette[fi].slice(1).match(/../g).map(s=>parseInt(s,16));
    const heights=face.map(i=>pts[i][1]);
    for(let y=Math.ceil(Math.min(...heights));y<=Math.max(...heights);y++){
      const crossings=[];
      for(const [p,q] of sides){
        if((p[1]>y)===(q[1]>y))continue;
        const t=(y-p[1])/(q[1]-p[1]);
        crossings.push([p[0]+t*(q[0]-p[0]), p[2]+t*(q[2]-p[2])]);
      }
      crossings.sort((l,r)=>l[0]-r[0]);
      for(let j=0;j+1<crossings.length;j+=2){
        const [l,z]=crossings[j], [r,end]=crossings[j+1];
        if(l>=r)continue;
        for(let x=Math.ceil(l);x<r;x++){
          const i=y*w+x, d=z+(end-z)*(x-l)/(r-l);
          if(depth[i]>=d)continue;
          depth[i]=d;
          const k=4*i, shade=1.07-.14*y/h;
          pixels.data[k]=rgb[0]*shade;
          pixels.data[k+1]=rgb[1]*shade;
          pixels.data[k+2]=rgb[2]*shade;
          pixels.data[k+3]=255;
        }
      }
    }
  });
  if(!wire)ctx.putImageData(pixels,0,0);
  const visible=(x,y,z)=>{
    const i=Math.round(y)*w+Math.round(x);
    return wire || z+dpi*.5>=Math.min(depth[i-1],depth[i+1],depth[i-w],depth[i+w]);
  };
  ctx.lineWidth=dpi*(wire?1.35:1.55);
  ctx.strokeStyle=ink;
  ctx.lineCap="round";
  ctx.beginPath();
  for(const [p,q] of edges.values()){
    const n=Math.max(1,Math.ceil(Math.hypot(q[0]-p[0],q[1]-p[1])));
    let pen=false;
    for(let j=0;j<=n;j++){
      const t=j/n,x=p[0]+(q[0]-p[0])*t,y=p[1]+(q[1]-p[1])*t,z=p[2]+(q[2]-p[2])*t;
      if(visible(x,y,z)){
        if(pen)ctx.lineTo(x,y);else ctx.moveTo(x,y);
        pen=true;
      }else pen=false;
    }
  }
  ctx.stroke();
  for(const [x,y,z] of pts){
    if(!visible(x,y,z))continue;
    ctx.fillStyle=wire?"#f7b466":"#fffaf0";
    ctx.beginPath();ctx.arc(x,y,dpi*(box.width>450?3.35:2.6),0,2*Math.PI);
    ctx.fill();ctx.stroke();
  }
}
function refresh(){if(!frame)frame=requestAnimationFrame(draw)}
function load(index){
  current=(index+models.length)%models.length;
  [yaw,pitch]=initial[current];
  const {faces,vertices}=models[current];
  const e=faces.reduce((s,f)=>s+f.length,0)/2;
  byId("model").textContent=labels[current];
  byId("model").href=local(paths[current])+(current===2?"#rost-vigh":"");
  byId("number").textContent=(ru?"РИС. ":"FIG. ")+"0"+(current+1)+" / 03";
  byId("counts").textContent=ru?
    faces.length+" граней · "+e+(e===21?" ребро":" рёбер")+" · "+vertices.length+(vertices.length===14?" вершин":" вершины"):
    faces.length+" faces · "+e+" edges · "+vertices.length+" vertices";
  refresh();
}
byId("prev").onclick=()=>load(current-1);
byId("next").onclick=()=>load(current+1);
byId("reset").onclick=()=>{wire=false;byId("edges").setAttribute("aria-pressed","false");load(current)};
byId("edges").onclick=()=>{wire=!wire;byId("edges").setAttribute("aria-pressed",String(wire));refresh()};
let grab;
canvas.onpointerdown=e=>{
  if(!e.isPrimary || e.button!==0)return;
  canvas.setPointerCapture(e.pointerId);
  grab=[e.clientX,e.clientY,yaw,pitch];
};
canvas.onpointermove=e=>{
  if(!grab || !canvas.hasPointerCapture(e.pointerId))return;
  yaw=grab[2]-(e.clientX-grab[0])*.009;
  pitch=grab[3]+(e.clientY-grab[1])*.009;
  refresh();
};
canvas.onlostpointercapture=()=>{grab=null};
canvas.onkeydown=e=>{
  const delta={ArrowLeft:[.12,0],ArrowRight:[-.12,0],ArrowUp:[0,-.12],ArrowDown:[0,.12]}[e.key];
  if(!delta)return;
  e.preventDefault();yaw+=delta[0];pitch+=delta[1];refresh();
};
new ResizeObserver(refresh).observe(canvas);
load(0);
