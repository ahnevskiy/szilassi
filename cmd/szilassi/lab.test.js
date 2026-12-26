"use strict";
// node --test cmd/szilassi/lab.test.js
const test = require("node:test");
const assert = require("node:assert/strict");
const makeLab = require("./lab.js");

const {schemeA: {Triples: triples, Faces: faces}, reference: family, makeFlow} = require("./flow.js");
const {initial, evaluate, move, step} = makeLab(triples, faces, family(2));
const close = (x,y) => assert.ok(Math.abs(x-y) < 1e-10, x + " differs from " + y);
const side = ([a,b,c,d],[x,y,z]) => a*x + b*y + c*z - d;

test("coordinates, angles including reflex corners, and scale", () => {
  for (const [a,energy] of [[1,127.65755878467932],[1.5,126.20574123683267],[2,124.83567473579765]]) {
    const s = evaluate(family(a).map((p,i) => p.map(x => x*(i+1))));
    close(s.energy,energy);
    close(s.K.reduce((x,y) => x+y),0);
    assert.equal(s.K.filter(x => x>0).length,6);
    for (const p of s.planes) close(Math.hypot(...p.slice(0,3)),1);
    triples.forEach((t,v) => t.forEach(i => close(side(s.planes[i],s.vertices[v]),0)));
  }
  close(initial.minEdge,1);
  close(initial.diameter,12);
  close(initial.minArea,11);
  close(initial.K[5],-4.215440037523207);
  const scaled = evaluate(family(2).map(([a,b,c,d]) => [a,b,c,d*3]));
  close(scaled.minEdge,3);
  close(scaled.diameter,36);
  close(scaled.minArea,99);
  close(scaled.margin,initial.margin);
  close(scaled.energy,initial.energy);
});

test("parallel shift preserves curvature up to the determinant boundary", () => {
  for (const h of [-1.4,-.25,0,.25,.7499999]) {
    const s = move(initial,0,0,0,h);
    close(s.vertices[0][0]-s.vertices[1][0],1+2*h/3);
    close(s.vertices[6][1]-s.vertices[9][1],9);
    s.K.forEach((k,i) => close(k,initial.K[i]));
  }
  for (const h of [-2,-1.5,-1.5+1e-12,.75,1]) assert.equal(move(initial,0,0,0,h),null);
});

test("reject singular vertices, unintended incidences, crossings and invalid data", () => {
  for (const [i,p] of [[1,[6,0,-2,6]], [3,[-2,2,-3,4]], [2,[0,1,-1,6]],
                      [5,[0,-1,-1,6]], [0,[0,0,0,1]], [3,[NaN,1,2,3]]]) {
    const planes = family(2);
    planes[i] = p;
    assert.equal(evaluate(planes),null);
  }
  assert.equal(move(initial,0,Math.PI/2,0),null);
  assert.equal(move(initial,7,0,0),null);
});

test("only one plane tilts about the mean of its vertices before shifting", () => {
  for (let i=0; i<7; i++) {
    const next = move(initial,i,.01,-.02,.04);
    assert.ok(next);
    const meanSide = faces[i].reduce((s,v) => s+side(next.planes[i],initial.vertices[v]),0)/6;
    close(meanSide,-.04);
    for (let j=0; j<7; j++) if (i!==j) assert.deepEqual(next.planes[j],initial.planes[j]);
  }
});

test("deterministic descent with a minimum relative edge length", () => {
  assert.equal(step(initial,0),null);
  assert.equal(step(initial,.02,1),null);
  const original = JSON.stringify(initial);
  assert.deepEqual(step(initial,.02,.02),step(initial,.02,.02));
  let state = initial, scale = .02;
  for (let i=0; i<100; i++) {
    const next = step(state,scale,.02);
    if (!next) {
      scale /= 2;
      continue;
    }
    assert.ok(next.energy < state.energy);
    assert.ok(next.minEdge/next.diameter >= .02);
    assert.ok(next.margin > 1e-9);
    assert.equal(next.planes.filter((p,j) => p !== state.planes[j]).length,1);
    close(next.K.reduce((a,b) => a+b),0);
    state = next;
  }
  assert.ok(state.energy < 110);
  assert.equal(JSON.stringify(initial),original);
});

// Independently recompute the 49 signs using exact integers for the
// actual binary64 coefficients, including all intermediate states.
function exactSigns(planes) {
  const rows = planes.map(p => p.map(n => {
    const scaled = n * 2**128;
    assert.ok(Number.isInteger(scaled));
    return BigInt(scaled);
  }));
  const det3 = ([a,b,c],[d,e,f],[g,h,i]) =>
    a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g);
  const values = triples.map(([i,j,k])=>det3(rows[i],rows[j],rows[k]));
  for(let i=0;i<4;i++) for(let j=i+1;j<5;j++)
    for(let k=j+1;k<6;k++) for(let l=k+1;l<7;l++) {
      const [a,b,c,d]=[rows[i],rows[j],rows[k],rows[l]];
      values.push(-a[3]*det3(b,c,d) + b[3]*det3(a,c,d)
                  -c[3]*det3(a,b,d) + d[3]*det3(a,b,c));
    }
  assert.equal(values.length,49);
  assert.ok(values.every(x=>x!==0n));
  return values.map(x=>x>0n);
}

test("six complete trajectories preserve the arrangement and the curvature signs", () => {
  for(const a of [1,1.5,2]) for(const guard of [.02,0]) {
    const lab=makeLab(triples,faces,family(a));
    const run=makeFlow(lab,lab.initial,guard);
    const signs=exactSigns(family(a));
    while (run.next()) {}
    assert.equal(run.reason,"resolution");
    let previous;
    for (const state of run.history) {
      assert.deepEqual(exactSigns(state.planes),signs);
      assert.equal(state.K.filter(x=>x>0).length,6);
      assert.equal(state.K.filter(x=>x<0).length,8);
      close(state.K.reduce((a,b)=>a+b,0),0);
      assert.ok(state.minEdge/state.diameter>=guard);
      triples.forEach((tri,i)=>tri.forEach(f=>close(side(state.planes[f],state.vertices[i]),0)));
      if(previous) {
        assert.ok(state.energy<previous.energy);
        assert.equal(state.planes.filter((p,j)=>p!==previous.planes[j]).length,1);
      }
      previous=state;
    }
    assert.ok(previous.energy<105);
    assert.ok(previous.minEdge/previous.diameter<guard+1e-5);
  }
});
