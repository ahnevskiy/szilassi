"use strict";

const $ = id => document.getElementById(id);
const embedded = $("model").textContent.trim();
// The portable export can be opened anywhere, without a sibling docs directory.
if (embedded) $("mapLink").replaceWith("Szilassi");
const model = embedded ? JSON.parse(embedded) : {...schemeA, Planes:reference(2)};
const {Triples:triples, Faces:faces} = model;
const colors = [[55,194,179], [248,156,72], [118,158,253], [250,112,130],
                [191,147,251], [234,202,70], [132,202,102]];
const canvas = document.querySelector("canvas"), ctx = canvas.getContext("2d");
const idOf = i => triples[i].join("");
const fmt = (n,k=2) => n.toFixed(k).replace(".",szLocale.decimal).replace("-","−");
const signed = (n,k) => (n>0?"+":"")+fmt(n,k);
const small = n => n<.001 ? n.toExponential(2).replace(".",szLocale.decimal).replace("-","−") : fmt(n,5);
const angleText = k => radians ? signed(k,3) : signed(k*180/Math.PI,2)+"°";
let lab, state, run, cursor, timer, baseline, chosenA;
let tab = "flow", selected = -1, point = -1, hover = -1, radians = false, byK = true;
let yaw, pitch, zoom, drag, frame, image, depth, owner, markers = [];
function color(k) {
  const t = Math.min(1,Math.abs(k)/(1.46*Math.PI));
  const [a,b]=k<0 ? [[175,219,233],[23,72,171]] : [[255,210,155],[207,60,20]];
  return "rgb("+a.map((v,i)=>Math.round(v+(b[i]-v)*t)).join(",")+")";
}

function reset() {
  yaw = 1.1; pitch = 1.35; zoom = 1;
  if ($("solo").checked) {
    const [x,y,z] = state.planes[selected];
    yaw = Math.atan2(x, y); pitch = Math.atan2(Math.hypot(x, y), z);
  }
  redraw();
}
function rotate([x,y,z]) {
  const u = x*Math.cos(yaw) - y*Math.sin(yaw), v = x*Math.sin(yaw) + y*Math.cos(yaw);
  return [u, v*Math.cos(pitch) - z*Math.sin(pitch), v*Math.sin(pitch) + z*Math.cos(pitch)];
}
function redraw() {
  if (!frame) frame = requestAnimationFrame(render);
}
function render() {
  frame = 0;
  if (!image) return;
  const {vertices, planes} = state;
  const w = canvas.width, h = canvas.height, solo = $("solo").checked;
  const points = vertices.map(rotate), visible = solo ? faces[selected].map(i => points[i]) : points;
  const [left, top] = [0,1].map(k => Math.min(...visible.map(p => p[k])));
  const [right, bottom] = [0,1].map(k => Math.max(...visible.map(p => p[k])));
  const scale = zoom * (solo ? .72 : .85) * Math.min(w/(right-left), h/(bottom-top));
  const screen = points.map(([x,y,z]) => [w/2 + scale*(x-(left+right)/2), h*.50 - scale*(y-(top+bottom)/2), z]);
  depth.fill(-Infinity); owner.fill(-1);
  const palette = colors.map((rgb, i) => {
    const [x,y,z] = rotate(planes[i]);
    const light = .77 + .25*Math.abs((z + .45*y - .3*x) / Math.hypot(x,y,z));
    if (selected === i) return colors[i].map(c=>c*light);
    if (byK) {
      const tone = [.71,.33,.68,.26,.56,.45,.12][i] + .23*Math.abs(z) + .08*y + (selected >= 0 ? .12 : 0);
      return [74,117,129].map((c,k)=>c+tone*[141,115,107][k]);
    }
    return rgb.map(c => selected < 0 ? c*light : 148 + c*.24);
  });

  // Interpolate depth along each edge, then across each even–odd span of the face.
  faces.forEach((face, i) => {
    if (solo && i !== selected) return;
    const polygon = face.map(v => screen[v]);
    for (let y = 0; y < h; y++) {
      const line = y+.5, hits = [];
      for (let j = 0; j < polygon.length; j++) {
        const a = polygon[j], b = polygon[(j+1)%polygon.length];
        if ((a[1] > line) === (b[1] > line)) continue;
        const t = (line-a[1])/(b[1]-a[1]);
        hits.push([a[0]+t*(b[0]-a[0]), a[2]+t*(b[2]-a[2])]);
      }
      hits.sort((a,b) => a[0]-b[0]);
      for (let j = 0; j < hits.length; j += 2) {
        const [l,zl] = hits[j], [r,zr] = hits[j+1];
        for (let x = Math.max(0, Math.ceil(l-.5)); x < w && x+.5 < r; x++) {
          const k = y*w+x, z = zl + (x+.5-l)/(r-l)*(zr-zl);
          if (z > depth[k]) { depth[k] = z; owner[k] = i; }
        }
      }
    }
  });
  const pixels = image.data;
  for (let k = 0; k < owner.length; k++) {
    const i = owner[k], p = k*4;
    if (i < 0) { pixels[p+3] = 0; continue; }
    const edge = i !== owner[k-1] || i !== owner[k+1] || i !== owner[k-w] || i !== owner[k+w];
    const rgb = edge ? [42,68,82] : palette[i];
    pixels[p] = rgb[0]; pixels[p+1] = rgb[1]; pixels[p+2] = rgb[2]; pixels[p+3] = 255;
  }
  ctx.putImageData(image, 0, 0);
  // Probe a small patch of the depth buffer. Hidden vertices get dotted outlines.
  const rx=w/canvas.clientWidth, ry=h/canvas.clientHeight;
  ctx.save();
  ctx.scale(rx,ry);
  markers = [];
  for (let v=0; v<screen.length; v++) {
    if (solo && !faces[selected].includes(v)) continue;
    const [px,py,z] = screen[v];
    let visible=solo;
    const dist=Math.ceil(2*rx);
    for(let i=-dist; i<=dist&&!visible; i++) for(let j=-dist; j<=dist; j++) {
      const x=Math.floor(px+i), y=Math.floor(py+j);
      if (x<0||y<0||x>=w||y>=h) continue;
      const k=y*w+x;
      if (triples[v].includes(owner[k]) && Math.abs(z-depth[k])*scale < 6*rx) {visible=true;break;}
    }
    const focus = point===v || hover===v;
    if (!visible && !$("xray").checked && !focus) continue;
    if (!byK && !solo && !$("labels").checked && !focus) continue;
    const r=(byK ? 4.5+Math.min(5,Math.abs(state.K[v])*1.1) : 3)*(visible?1:.82)*Math.min(1,canvas.clientWidth/440+.15);
    markers.push({v,x:px/rx,y:py/ry,z,r,visible,focus});
  }
  markers.sort((a,b) => Number(a.focus)-Number(b.focus)||a.z-b.z);
  ctx.font="bold 12px Consolas, monospace";
  ctx.textBaseline="middle";
  const labels = [];
  for (const {v,x,y,r,visible,focus} of markers) {
    ctx.save();
    ctx.globalAlpha=visible||focus ? 1 : .72;
    const circle = radius => {ctx.beginPath();ctx.arc(x,y,radius,0,Math.PI*2);};
    if (focus) {
      circle(r+4);ctx.strokeStyle="#173445";ctx.lineWidth=2;ctx.stroke();
    }
    circle(r);
    ctx.fillStyle=byK ? color(state.K[v]) : "#1d384b";
    ctx.fill();
    if (!visible) ctx.setLineDash([2,2]);
    ctx.strokeStyle="white";ctx.lineWidth=1.8;ctx.stroke();
    circle(r+1);
    ctx.strokeStyle=visible?"#16374666":"#284c60";ctx.lineWidth=1;ctx.stroke();
    ctx.restore();
    if (solo || $("labels").checked || point===v) {
      let lx,ly;
      for(const [dx,dy] of [[x<canvas.clientWidth/2?-1:1,0],[0,-1],[0,1],[x<canvas.clientWidth/2?1:-1,0]]) {
        lx=Math.min(canvas.clientWidth-14,Math.max(14,x+dx*(r+15)));
        ly=Math.min(canvas.clientHeight-8,Math.max(8,y+dy*(r+10)));
        if (!labels.some(([a,b])=>Math.abs(a-lx)<25&&Math.abs(b-ly)<14))break;
      }
      labels.push([lx,ly]);
      ctx.textAlign="center";ctx.lineWidth=3.5;ctx.lineJoin="round";
      ctx.strokeStyle="white";ctx.strokeText(idOf(v),lx,ly);
      ctx.fillStyle="#122e41";ctx.fillText(idOf(v),lx,ly);
    }
  }
  ctx.restore();
  const over=markers.find(m=>m.v===hover);
  $("tip").hidden=!over;
  if (over) {
    $("tip").textContent=idOf(over.v)+"  "+angleText(state.K[over.v]);
    $("tip").style.left=Math.max(2,Math.min(canvas.clientWidth-135,over.x+14))+"px";
    $("tip").style.top=Math.max(2,over.y-37)+"px";
  }
}
function markerAt(e) {
  return markers.findLast(m=>Math.hypot(m.x-e.offsetX,m.y-e.offsetY)<=m.r+5)?.v??-1;
}
function magnify(factor) {
  zoom = Math.min(5, Math.max(.3, zoom*factor)); redraw();
}
$("reset").onclick=reset;
$("minus").onclick = () => magnify(.8);
$("plus").onclick = () => magnify(1.25);
canvas.onwheel = e => { e.preventDefault(); magnify(Math.exp(-e.deltaY*.001)); };
canvas.onkeydown = e => {
  const step = {ArrowLeft:[.12,0],ArrowRight:[-.12,0],ArrowUp:[0,-.12],ArrowDown:[0,.12]}[e.key];
  if (step) { e.preventDefault(); yaw += step[0]; pitch += step[1]; redraw(); }
};
canvas.onpointerdown = e => {
  canvas.setPointerCapture(e.pointerId);
  drag = {x:e.clientX, y:e.clientY, yaw, pitch};
};
canvas.onpointermove = e => {
  if (!drag) {
    const v=markerAt(e);
    if (v!==hover) {hover=v;redraw();}
    return;
  }
  hover=-1;
  yaw = drag.yaw - (e.clientX-drag.x)*.009;
  pitch = drag.pitch + (e.clientY-drag.y)*.009;
  redraw();
};
canvas.onpointerleave=()=>{hover=-1;redraw()};
canvas.onpointerup = e => {
  if (drag && Math.hypot(e.clientX-drag.x,e.clientY-drag.y) < 4) {
    const v=markerAt(e);
    const x = Math.floor(e.offsetX*canvas.width/canvas.clientWidth);
    const y = Math.floor(e.offsetY*canvas.height/canvas.clientHeight);
    const f=owner[y*canvas.width+x]??-1;
    if (v>=0) changeTab("defects",v);
    else if (f>=0) changeTab("editor",f);
    else changeTab("flow");
  }
  drag = null;
};
canvas.onpointercancel = () => { drag = null; };
new ResizeObserver(() => {
  const ratio = Math.min(2, 1750/Math.max(canvas.clientWidth,canvas.clientHeight));
  canvas.width = Math.max(1, canvas.clientWidth*ratio); canvas.height = Math.max(1, canvas.clientHeight*ratio);
  image = ctx.createImageData(canvas.width, canvas.height);
  depth = new Float64Array(canvas.width*canvas.height);
  owner = new Int8Array(depth.length);
  redraw();
}).observe(canvas);

function equation([a,b,c,d]) {
  const terms = [a,b,c].map((n,k) => Math.abs(n)<.00005 ? "" : (n<0?" − ":" + ") +
    (Math.abs(n)===1?"":fmt(Math.abs(n),4))+"xyz"[k]);
  return terms.join("").replace(/^ \+ /,"").replace(/^ − /,"−")+" = "+fmt(d,4);
}
const buttons=faces.map((_,i)=>{
  const b=document.createElement("button");
  b.textContent=i;
  b.setAttribute("aria-label",szLocale.t("Плоскость ")+i);
  b.style.setProperty("--face","rgb("+colors[i]+")");
  b.onclick=()=>select(i);
  $("planes").append(b);
  return b;
});
const pointButtons=triples.map((_,i)=>{
  const b=document.createElement("button");
  b.innerHTML="<i></i>"+idOf(i)+"<b></b>";
  b.onclick=()=>{point=i;sync()};
  b.onmouseenter=()=>{hover=i;redraw()};
  b.onmouseleave=()=>{hover=-1;redraw()};
  $("points").append(b);
  return b;
});
function showPoints() {
  pointButtons.forEach((b,i)=>{
    b.setAttribute("aria-pressed",i===point);
    b.firstChild.style.background=color(state.K[i]);
    b.lastChild.textContent=angleText(state.K[i]);
  });
  const k=state.K[point];
  $("currentVertex").innerHTML="<b>"+idOf(point)+" · "+(k>0?szLocale.t("Положительный дефект"):szLocale.t("Седловая вершина"))+
    szLocale.t("</b>Сумма углов ")+fmt(360-k*180/Math.PI)+szLocale.t("°<br>Координаты (")+state.vertices[point].map(x=>fmt(x,3)).join(" · ")+")";
}
$("unit").onclick=()=>{radians=!radians;$("unit").textContent=radians?szLocale.t("В градусах"):szLocale.t("В радианах");sync()};
$("labels").onchange=$("xray").onchange=redraw;
$("byK").onclick=$("byFace").onclick=e=>{
  byK=e.currentTarget===$("byK");
  $("byK").setAttribute("aria-pressed",byK);
  $("byFace").setAttribute("aria-pressed",!byK);
  $("key").hidden=!byK;
  redraw();
};
const sliders=[szLocale.t("Наклон I"),szLocale.t("Наклон II"),szLocale.t("Сдвиг по нормали")].map((label,i)=>{
  const el=document.createElement("label");
  el.innerHTML=label+'<output></output><input type="range" min="-18" max="18" step="0.01" value="0" aria-label="'+label+'">';
  $("sliders").append(el);
  const input=el.querySelector("input");
  input.oninput=edit;
  return {input,out:el.querySelector("output")};
});
let accepted=[0,0,0], baselineA;
function select(i) {
  const wasSolo=$("solo").checked;
  selected=i;
  baseline=state;
  baselineA=cursor===0?chosenA:null;
  accepted=[0,0,0];
  const span=state.diameter*.18;
  Object.assign(sliders[2].input,{min:-span,max:span,step:"any"});
  sliders.forEach(({input})=>input.value=0);
  buttons.forEach((b,j)=>b.setAttribute("aria-pressed",j===i));
  $("detail").hidden=i<0;
  $("hint").hidden=i>=0;
  $("idFace").textContent=i<0?"":i;
  if (i<0) $("solo").checked=false;
  $("warning").classList.remove("alert");
  $("warning").textContent=szLocale.t("Наклоны вокруг центра грани. При правке начинается новая траектория.");
  if (wasSolo) reset();
  sync();
}
function edit() {
  const values=sliders.map(({input})=>input.valueAsNumber);
  const [u,v,h]=values;
  const next=values.every(x=>x===0)?baseline:lab.move(baseline,selected,u*Math.PI/180,v*Math.PI/180,h);
  $("warning").classList.toggle("alert",!next);
  if (!next) {
    sliders.forEach(({input},i)=>input.value=accepted[i]);
    $("warning").textContent=szLocale.t("Достигнута граница допустимых знаков. Сохранено последнее допустимое положение.");
    return;
  }
  $("warning").textContent=szLocale.t("Изменена только плоскость ")+selected+szLocale.t(". Остальные шесть остались на месте.");
  accepted=values;
  chosenA=values.every(x=>x===0)?baselineA:null;
  startRun(next);
}
function showEditor() {
  buttons.forEach((b,i)=>b.title=equation(state.planes[i]));
  if (selected>=0) {
    $("corners").textContent=faces[selected].map(idOf).join(" ");
    $("equation").textContent=equation(state.planes[selected]);
    sliders.forEach(({out},i)=>out.textContent=signed(accepted[i],i===2?4:2)+(i!==2?"°":""));
    $("undoFace").disabled=$("apply").disabled=accepted.every(x=>x===0);
  }
  $("tilt").hidden=chosenA===null||cursor>0;
  if (!$("tilt").hidden) {
    $("value").textContent=fmt(chosenA);
    $("slope").value=chosenA;
  }
}
$("all").onclick=()=>select(-1);
$("solo").onchange=reset;
$("undoFace").onclick=()=>{chosenA=baselineA;startRun(baseline);select(selected)};
$("apply").onclick=()=>select(selected);
$("slope").oninput=()=>{
  chosenA=$("slope").valueAsNumber;
  const next=lab.evaluate(reference(chosenA));
  if (next) {startRun(next);select(selected)}
};
function changeTab(name, index) {
  pause();
  const solo=$("solo").checked;
  if (name!=="editor") {
    $("solo").checked=false;
    selected=-1;
    if (solo) reset();
  }
  tab=name;
  point=name==="defects"?(index??(point>=0?point:0)):-1;
  hover=-1;
  for (const b of document.querySelectorAll("[data-tab]")) {
    const chosen=b.dataset.tab===name;
    $(b.dataset.tab).hidden=!chosen;
    b.setAttribute("aria-pressed",chosen);
  }
  if(name==="editor")select(index??(selected>=0?selected:0));
  else sync();
}
document.querySelectorAll("[data-tab]").forEach(b=>b.onclick=()=>{
  if(tab!==b.dataset.tab) changeTab(b.dataset.tab);
});

function plot() {
  const n=run.history.length-1, first=run.history[0].energy, last=run.history[n].energy;
  const delta=state.energy/first-1;
  $("change").textContent=fmt(100*delta,2)+" %";
  $("energy").textContent=fmt(state.energy,3);
  $("begin").textContent=szLocale.t("Старт ")+fmt(first);
  $("finish").textContent=n?szLocale.t("Шаг ")+n+" · "+fmt(last):szLocale.t("Шаг 0");
  const points=run.history.map((s,i)=>[4+312*i/(n||1),6+79*(first-s.energy)/Math.max(first-last,1e-10)]);
  const line="M"+points.map(p=>p.join(",")).join(" L");
  $("curve").setAttribute("d",line);
  $("area").setAttribute("d",n?line+" L316 88 H4 Z":"");
  $("dot").setAttribute("cx",points[cursor][0]);
  $("dot").setAttribute("cy",points[cursor][1]);
}
function sync() {
  const {K,energy,minEdge,diameter,margin}=state;
  const n=run.history.length-1, pos=K.filter(x=>x>0).length;
  $("progress").textContent=szLocale.t("Шаг ")+cursor+" / "+n;
  Object.assign($("seek"),{max:n,value:cursor,disabled:n===0});
  $("back").disabled=cursor===0;
  $("counts").textContent=(K.length-pos)+szLocale.t(" седловых · ")+pos+szLocale.t(" положительных");
  $("sum").textContent=fmt(Math.abs(K.reduce((a,x)=>a+x,0))*180/Math.PI,4)+"°";
  $("total").textContent=fmt(energy,3);
  $("ratio").textContent=small(100*minEdge/diameter)+" %";
  $("short").textContent=edgeInfo(state,faces).map(idOf).join("–");
  $("margin").textContent=small(margin)+" · "+state.closestPlanes;
  $("margin").classList.toggle("alert",margin<1e-6);
  $("ratio").classList.toggle("alert",minEdge/diameter<.001);
  if (tab==="flow") {
    plot();
    const reason=cursor===n?run.reason:"";
    const blocked=state.minEdge/state.diameter<run.guard;
    const finished=reason!==""&&!blocked;
    $("play").disabled=blocked||(finished&&!n);
    $("step").disabled=blocked||!!timer||finished;
    $("play").textContent=timer?szLocale.t("Ⅱ Пауза"):finished?szLocale.t("↺ Повторить"):cursor>0?szLocale.t("▶ Продолжить"):szLocale.t("▶ Запустить");
    let status=blocked?szLocale.t("Ребро уже короче выбранного порога. Снизьте порог или верните стартовую форму."):
      reason==="limit"?szLocale.t("Остановка после 1 500 шагов. Достигнут лимит опыта."):
      finished?szLocale.t("Нет улучшения до шага 10⁻⁶ рад. Это локальная остановка."):
      timer?szLocale.t("Ищем наклон, уменьшающий сумму квадратов дефектов."):
      n?szLocale.t("Пауза. Выберите шаг на шкале или продолжите поиск."):
      szLocale.t("На каждом шаге проверим 28 наклонов и выберем наибольшее снижение энергии.");
    if (!blocked && minEdge/diameter<.001) status+=szLocale.t(" Ребро почти исчезло.");
    else if (!blocked && margin<1e-6) status+=szLocale.t(" Близок к нулю определитель ")+state.closestPlanes+".";
    $("status").classList.toggle("alert",blocked||margin<1e-6||minEdge/diameter<.001);
    $("status").textContent=status;
  } else if (tab==="defects") showPoints();
  else showEditor();
  redraw();
}
function pause() {
  if (timer) cancelAnimationFrame(timer);
  timer=0;
}
function startRun(s) {
  pause();
  state=s;cursor=0;
  run=makeFlow(lab,s,Number($("guard").value));
  sync();
}
function seek(i) {
  pause();
  cursor=i;
  state=run.history[i];
  if (tab==="editor") select(selected);
  else sync();
}
function advance() {
  if (cursor+1===run.history.length&&!run.next())return false;
  state=run.history[++cursor];
  return true;
}
$("step").onclick=()=>{advance();sync()};
$("play").onclick=()=>{
  if (timer) {pause();sync();return;}
  if (run.reason&&cursor===run.history.length-1)seek(0);
  let last=0;
  function tick(time) {
    const speed=Number($("speed").value);
    if (speed&&last&&time-last<1000/speed-.4) {timer=requestAnimationFrame(tick);return;}
    last=time;
    timer=requestAnimationFrame(tick);
    const start=performance.now();
    do {
      if (!advance()) {pause();break;}
    } while (!speed && performance.now()-start<13);
    sync();
  }
  timer=requestAnimationFrame(tick);
  sync();
};
$("back").onclick=()=>seek(0);
$("seek").oninput=()=>seek($("seek").valueAsNumber);
$("guard").onchange=()=>{chosenA=cursor===0?chosenA:null;startRun(state)};
$("save").onclick=()=>{
  const data={scheme: {triples,faces}, guard:run.guard, cursor, reason:run.reason,
    model:state, units:{K:"rad",energy:"rad²"}, trajectory:run.history.map((s,i)=>({
      step:i, scale:run.scales[i], planes:s.planes, energy:s.energy, K:s.K,
      edgeRatio:s.minEdge/s.diameter, margin:s.margin, closestPlanes:s.closestPlanes
    }))};
  const link=document.createElement("a");
  link.href=URL.createObjectURL(new Blob([JSON.stringify(data,null,2)],{type:"application/json"}));
  link.download="szilassi-step-"+cursor+".json";
  link.click();
  setTimeout(()=>URL.revokeObjectURL(link.href),2000);
};
const isStandard=JSON.stringify(reference(model.Planes[1][2]))===JSON.stringify(model.Planes)&&[1,2].includes(model.Planes[1][2]);
if (!isStandard) $("start").add(new Option(szLocale.t("Из генератора"),"custom"));
for (const a of [2,1.5,1])$("start").add(new Option(szLocale.t("Эталон · a = ")+fmt(a,1),String(a)));
$("start").value=isStandard?String(model.Planes[1][2]):"custom";
function restart() {
  chosenA=$("start").value==="custom"?null:Number($("start").value);
  lab=makeLab(triples,faces,chosenA===null?model.Planes:reference(chosenA));
  if (lab.initial.minEdge/lab.initial.diameter<Number($("guard").value)) $("guard").value="0";
  startRun(lab.initial);
  changeTab("flow");
  reset();
}
$("start").onchange=$("restart").onclick=restart;
restart();
