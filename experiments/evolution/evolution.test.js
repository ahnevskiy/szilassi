"use strict";

const test=require("node:test");
const assert=require("node:assert/strict");
const makeLab=require("../../cmd/szilassi/lab.js");
const {reference}=require("../../cmd/szilassi/flow.js");
const {T,F,edges,group,distances,distance,ratios,hull,curvature,det}=require("./geometry.js");
const {directions,pairedMove}=require("./search.js");
const {proposed}=require("./boundary.js");
const {experiment}=require("./run.js");
const recorded=require("./results.json");

const lab=makeLab(T,F,reference(2)), s=lab.initial;
const close=(a,b,tol=1e-10)=>assert.ok(Math.abs(a-b)<tol, a+" vs "+b);

test("42 gluing automorphisms, 91 distances, reflection, similarity and relabelling",()=>{
  assert.equal(group.length,42);
  assert.equal(edges.length,21);
  const a=distances(s);
  assert.equal(a.length,91);
  for (const p of group) {
    assert.equal(new Set(p.map).size,91);
    for (const [j,face] of F.entries()) {
      const cycle=F[+p.faces[j]], image=face.map(i=>p.vertices[i]);
      assert.ok(image.every((v,k)=>{
        const x=cycle.indexOf(v),y=cycle.indexOf(image[(k+1)%6]);
        return x!==-1 && y!==-1 && [1,5].includes((x-y+6)%6);
      }));
    }
    const vertices=p.vertices.map(i=>s.vertices[i].map((x,j)=>5+(j ? 2 : -2)*x));
    close(distance(a,distances({vertices,diameter:2*s.diameter})).d,0);
  }
  assert.ok(distance(a,distances(lab.move(s,0,0,0,.25))).d>.001);
});

test("oriented volume, exposed points and an independent formula for the tilt",()=>{
  for (const [a,b] of edges) for (const [x,y] of [[a,b],[b,a]]) {
    assert.equal(F.filter(f=>f.includes(x) && f[(f.indexOf(x)+1)%6]===y).length,1);
  }
  assert.deepEqual(hull(s),[6,9,10,12]);
  close(ratios(s).volume,0.04336419753086419);
  for (const i of F.keys()) for (const [u,v] of directions(.02)) {
    const next=lab.move(s,i,u,v);
    assert.ok(next);
    assert.deepEqual(proposed(s,i,u,v),next.planes[i]);
  }
  for (let i=1;i<=3;i++) {
    const paired=pairedMove(lab,s,i,.01,.005);
    assert.ok(paired);
    const vec=distances(paired);
    close(distance(vec,vec,group.filter(p=>p.faces==="0456123")).d,0);
  }
});

test("all runs, geometric first events, neutral shifts and constrained witnesses",()=>{
  const results=experiment();
  for (const [j,b] of results.baseline.entries()) {
    const old=recorded.baseline[j];
    assert.equal(b.snapshots[1].step,[142,220,111,319,207,163][j]);
    close(b.final.E,old.final.E,1e-6);
    assert.ok(b.snapshots[1].drift<5e-6);
    assert.ok(b.snapshots[2].drift<1e-7);
    for (const pass of [b.fine,b.coarse]) {
      assert.equal(Object.values(pass.counts).reduce((a,c)=>a+c),28);
    }
    assert.ok(b.fine.counts.numerical>0);
    assert.equal(b.fine.counts.improved,undefined);
    assert.deepEqual(b.coarse.examples.contact.checks,[0,2]);
    assert.equal(b.coarse.examples.contact.vertex,"136");
    if (!b.guard) assert.deepEqual(b.coarse.examples.edgeCollapse.checks,[1,-1]);
    assert.ok(b.release.deltaK<1e-12 && b.release.gain>b.release.restartGain+1e-4);
  }
  for (const [i,row] of results.matrices.at(-1).d.entries()) {
    row.forEach((v,j)=>close(v,recorded.matrices.at(-1).d[i][j],1e-6));
  }
  assert.ok(results.variants.filter(v=>v.change.paired).every(v=>v.final.halfTurnError<1e-12));
  assert.deepEqual(results.generated.map(r=>r.reason),
    ["resolution","resolution","resolution","guard","resolution","resolution"]);
  for (const [i,r] of results.concentration.entries()) {
    const q=lab.evaluate(r.planes);
    const {edge,area,volume}=ratios(q);
    assert.ok(edge>=r.guard && area>=r.area && volume>=r.volume);
    const {H,T:extra,C}=curvature(q,hull(q));
    const m=Math.min(...T.map(t=>Math.abs(det(...t.map(j=>q.planes[j])))));
    assert.ok(H>=4*Math.PI && extra>=m);
    close(C,recorded.concentration[i].final.C,1e-6);
    if (r.warm) assert.ok(C>.99);
  }
});
