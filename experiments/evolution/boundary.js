"use strict";

const {T,F,edges,labels,det,dot,cross} = require("./geometry.js");
const {directions} = require("./search.js");

// Recover the proposed equation also when lab.move refuses its endpoint.
function proposed(s,i,u,v) {
  const n=s.planes[i];
  const unit=p => p.map(x => x/Math.hypot(...p));
  const b1=unit(cross(Math.abs(n[2])<.9 ? [0,0,1] : [0,1,0],n));
  const b2=cross(n,b1);
  const a=unit(b1.map((x,j)=>n[j]+Math.tan(u)*x+Math.tan(v)*b2[j]));
  return [...a,F[i].reduce((sum,k)=>sum+dot(a,s.vertices[k]),0)/F[i].length];
}

const quartets=new Map();
for (const [v,t] of T.entries()) for (const f of F.keys()) if (!t.includes(f)) {
  const key=[...t,f].sort().join("");
  if (!quartets.has(key)) quartets.set(key,{t,v,f});
}
for (const [a,b] of edges) {
  const key=[...new Set([...T[a],...T[b]])].sort().join("");
  quartets.get(key).edge=[labels[a],labels[b]];
}

function numerator(a,b,c) {
  const x=cross(b,c),y=cross(c,a),z=cross(a,b);
  return x.map((w,j)=>a[3]*w+b[3]*y[j]+c[3]*z[j]);
}

function determinants(p) {
  const values=new Map();
  for (const t of T) values.set(t.join(""),det(...t.map(i=>p[i])));
  for (const [k,{t,f}] of quartets) {
    const rows=t.map(i=>p[i]);
    values.set(k,dot(p[f],numerator(...rows))-p[f][3]*det(...rows));
  }
  return values;
}

// Make all input doubles exact integers with a common positive multiplier.
// Root ordering, concurrence and incidence below use only BigInt. The
// search itself and the trigonometric proposal remain floating point.
function integerRow(p) {
  return p.map(x => {
    const n=x*2**128;
    if (!Number.isInteger(n)) throw new Error("Cannot encode coefficient exactly");
    return BigInt(n);
  });
}

function atRoot(old,i,row,{num,den}) {
  const p=old.slice();
  p[i]=old[i].map((x,j)=>x*(den-num)+row[j]*num);
  return p;
}

function vertex(p,v) {
  const rows=T[v].map(i=>p[i]);
  const a=[...numerator(...rows),det(...rows)];
  return a[3]<0n ? a.map(x=>-x) : a;
}

const difference=(a,b)=>a.slice(0,3).map((w,j)=>w*b[3]-b[j]*a[3]);
const side=(p,v,f)=>{
  const x=vertex(p,v);
  return dot(p[f],x) - p[f][3]*x[3];
};

function incidence(p,{t,f,v}) {
  const x=vertex(p,v);
  // For a unique first zero, any edge through v on the other face
  // must be carried by a plane g of v. Test each such line exactly.
  for (const [a,b] of edges) {
    if (!T[a].includes(f) || !T[b].includes(f)) continue;
    const g=t.find(k=>T[a].includes(k) && T[b].includes(k));
    if (g===undefined) continue;
    if (dot(difference(x,vertex(p,a)),difference(x,vertex(p,b)))>=0n) continue;
    const j=F[g].indexOf(v);
    const prev=F[g][(j+5)%6], next=F[g][(j+1)%6];
    // Two incident segments touch the interior of a nonincident side.
    // Neighbours stay strictly on one side while v changes side, so
    // both segments cross that side just beyond the root.
    if (side(p,prev,f)*side(p,next,f)<=0n) throw new Error("Non-simple contact");
    return {type:"contact",edge:[labels[a],labels[b]],polygon:g};
  }
  // With the three incident lines tested, check polygon interior too.
  // Project along any axis with a nonzero normal coordinate.
  const drop=p[f].findIndex(x=>x!==0n);
  const [u,w]=[0,1,2].filter(j=>j!==drop);
  let inside=false;
  for (let j=0;j<6;j++) {
    const a=difference(vertex(p,F[f][j]),x), b=difference(vertex(p,F[f][(j+1)%6]),x);
    if ((a[w]>0n)!==(b[w]>0n) && (a[u]*b[w]-b[u]*a[w])*(b[w]-a[w])>0n) inside=!inside;
  }
  return {type:inside ? "insideFace" : "outsideFace"};
}

// These are first algebraic events along a specified *extrapolation*.
// A numerical margin test or length guard can intervene earlier.
function firstRoot(s,i,row) {
  const old=s.planes.map(integerRow), base=determinants(old);
  const trial=old.slice();
  trial[i]=integerRow(row);
  const roots=[];
  for (const [key,x] of determinants(trial)) {
    const y=base.get(key);
    if (x*y<=0n) roots.push({key,num:y<0n ? -y : y,den:y<0n ? x-y : y-x});
  }
  if (!roots.length) return null;
  const compare=(a,b)=>a.num*b.den-b.num*a.den;
  roots.sort((a,b)=>Math.sign(Number(compare(a,b))));
  const {key,num,den}=roots[0], t=Number(num)/Number(den);
  if (roots[1] && !compare(roots[0],roots[1])) return {key,t,type:"tie"};
  if (key.length===3) return {key,t,type:"singularTriple"};
  const q=quartets.get(key);
  const event=q.edge ? {key,t,type:"edgeCollapse",edge:q.edge} :
    {key,t,...incidence(atRoot(old,i,trial[i],roots[0]),q),vertex:q.t.join(""),face:q.f};
  if (!event.edge || num===den) return event;
  const second=roots[1] || {num:1n,den:1n};
  const before={num,den:2n*den};
  const after={num:num*second.den+den*second.num,den:2n*den*second.den};
  const [a,b]=event.edge.map(z=>labels.indexOf(z));
  const check=r=>{
    const p=atRoot(old,i,trial[i],r);
    if (q.edge) {
      const normals=T[a].filter(x=>T[b].includes(x)).map(j=>p[j]);
      return Math.sign(Number(dot(cross(...normals),difference(vertex(p,b),vertex(p,a)))));
    }
    const cycle=F[event.polygon], j=cycle.indexOf(q.v);
    // Opposite signs of the endpoints against each other's line
    // characterize a proper crossing in this plane.
    return [cycle[(j+5)%6],cycle[(j+1)%6]].filter(k=>{
      const g=T[k].find(l=>l!==event.polygon && q.t.includes(l));
      return side(p,q.v,q.f)*side(p,k,q.f)<0n && side(p,a,g)*side(p,b,g)<0n;
    }).length;
  };
  const x=check(before), y=check(after);
  if (!(q.edge ? x*y===-1 : x===0 && y===2)) throw new Error("Unverified event");
  // Convert the rational parameters for display without overflowing a double.
  const fraction=r=>Number((r.num<<90n)/r.den)/2**90;
  return {...event,bracket:[fraction(before),fraction(after)],checks:[x,y]};
}

function diagnose({lab,end:s},guard,scale) {
  const counts={}, examples={};
  for (const i of F.keys()) for (const [u,v] of directions(scale)) {
    const q=lab.move(s,i,u,v);
    let kind, event;
    if (q) {
      if (q.minEdge/q.diameter<guard) kind="guard";
      else kind=q.energy<s.energy-1e-12*s.energy ? "improved" : "noImprovement";
    } else {
      event=firstRoot(s,i,proposed(s,i,u,v));
      kind=event ? event.type : "numerical";
    }
    counts[kind]=(counts[kind]||0)+1;
    if (event && !examples[kind]) examples[kind]={i,u,v,...event};
  }
  return {scale,counts,examples};
}

module.exports={proposed,firstRoot,diagnose};
