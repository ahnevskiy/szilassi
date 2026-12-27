"use strict";

const {schemeA: {Triples: T, Faces: F}} = require("../../cmd/szilassi/flow.js");
const labels = T.map(t => t.join(""));
const pairs = T.flatMap((_, i) => T.slice(i+1).map((_, j) => [i, i+j+1]));
const pairIndex = (a,b) => pairs.findIndex(([i,j]) =>
  i===Math.min(a,b) && j===Math.max(a,b));
const edges = pairs.filter(([i,j]) => T[i].filter(k => T[j].includes(k)).length===2);
const dot = (a,b) => a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
const cross = (a,b) => [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]];
const sub = (a,b) => [a[0]-b[0], a[1]-b[1], a[2]-b[2]];
const det = (a,b,c) => dot(a,cross(b,c));

function* permutations(rest, prefix=[]) {
  if (!rest.length) yield prefix;
  for (const i of rest) yield* permutations(rest.filter(j => j!==i), [...prefix,i]);
}

// Each edge is determined by its two common face labels. Preserving all
// triples also preserves the adjacency and each face cycle up to reversal.
function automorphisms() {
  const result = [];
  for (const p of permutations(F.map((_,i) => i))) {
    const v = T.map(t => labels.indexOf(t.map(i => p[i]).sort().join("")));
    if (v.includes(-1)) continue;
    const map = pairs.map(([i,j]) => pairIndex(v[i], v[j]));
    result.push({faces:p.join(""), vertices:v, map});
  }
  return result;
}
const group = automorphisms();

function distances(s) {
  return pairs.map(([i,j]) => Math.hypot(...sub(s.vertices[i],s.vertices[j])) / s.diameter);
}

function distance(a,b,perms=group) {
  let best = Infinity, faces;
  for (const p of perms) {
    let d = 0;
    for (let k=0; k<a.length && d<best; k++) d = Math.max(d, Math.abs(a[k]-b[p.map[k]]));
    if (d<best) { best=d; faces=p.faces; }
  }
  return {d:best, faces};
}

// Signed tetrahedra work even for a concave planar face. The face cycles
// must orient every shared edge in opposite directions (see tests).
function volume(s) {
  const origin = s.vertices[0], v = s.vertices.map(p => sub(p,origin));
  let six = 0;
  for (const f of F) {
    for (let j=1; j+1<f.length; j++) six += det(v[f[0]],v[f[j]],v[f[j+1]]);
  }
  return Math.abs(six)/6;
}

// Identify the four extreme vertices directly on each initial shape.
// Under the strict hypotheses their indices are constant along a path:
// a change would require a fifth extreme point or a flat tetrahedron.
function hull(s) {
  const v=s.vertices;
  const positive=s.K.flatMap((k,i) => k>0 ? [i] : []);
  for (const a of positive) for (const b of positive) if (a<b)
    for (const c of positive) if (b<c) for (const d of positive) if (c<d) {
      const [x,y,z] = [b,c,d].map(i => sub(v[i],v[a]));
      const scale=det(x,y,z);
      if (Math.abs(scale) < 1e-12*s.diameter**3) continue;
      if (v.every(p => {
        const w=sub(p,v[a]);
        const l=det(w,y,z)/scale, m=det(x,w,z)/scale, n=det(x,y,w)/scale;
        return Math.min(l,m,n,1-l-m-n) >= -1e-10;
      })) return [a,b,c,d];
    }
  throw new Error("Cannot identify tetrahedral hull");
}

function curvature(s,extreme) {
  const H=extreme.reduce((sum,i) => sum+s.K[i],0);
  const P=s.K.reduce((sum,k) => sum+Math.max(k,0),0);
  return {H, T:P-H, C:H/P};
}

function ratios(s) {
  return {edge:s.minEdge/s.diameter, area:s.minArea/s.diameter**2, volume:volume(s)/s.diameter**3};
}

module.exports={T,F,labels,edges,group,distances,distance,det,dot,cross,sub,hull,ratios,curvature};
