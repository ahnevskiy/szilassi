"use strict";

// The offline page and the command-line experiment use exactly the same scheme and steps.
const schemeA = {
  Triples: "012 023 034 045 056 016 124 135 136 145 235 246 256 346".split(" ").map(t => [...t].map(Number)),
  Faces: [[0,1,2,3,4,5],[0,5,8,7,9,6],[1,0,6,11,12,10],[2,1,10,7,8,13],
          [3,2,13,11,6,9],[4,3,9,7,10,12],[5,4,12,11,13,8]],
};

function reference(a) {
  return [[0,0,1,0],[6,0,a,6],[0,2,-1,6],[-2,2,-3,6],
          [-6,0,a,6],[0,-2,-1,6],[2,-2,-3,6]];
}

function makeFlow(lab, initial, guard) {
  const history = [initial];
  const scales = [0];
  let scale = .02;
  const run = {history, scales, guard, reason: "", next};
  function next() {
    if (run.reason) return false;
    const state = history[history.length-1];
    if (state.minEdge/state.diameter < guard) {
      run.reason = "guard";
      return false;
    }
    if (history.length > 1500) {
      run.reason = "limit";
      return false;
    }
    while (scale >= 1e-6) {
      const improved = lab.step(state, scale, guard);
      if (improved) {
        history.push(improved);
        scales.push(scale);
        return true;
      }
      scale /= 2;
    }
    run.reason = "resolution";
    return false;
  }
  return run;
}

function edgeInfo(state, faces) {
  let min = Infinity, endpoints;
  for (const face of faces) {
    for (let i=0; i<face.length; i++) {
      const a=face[i], b=face[(i+1)%face.length];
      if (a>b) continue;
      const length = Math.hypot(...state.vertices[a].map((x,j)=>x-state.vertices[b][j]));
      if (length < min) { min=length; endpoints=[a,b]; }
    }
  }
  return endpoints;
}

if (typeof module !== "undefined") {
  module.exports = {schemeA, reference, makeFlow, edgeInfo};
  if (require.main === module) {
    const makeLab = require("./lab.js");
    const {Triples, Faces} = schemeA;
    for (const guard of [.02,0]) {
      for (const a of [1,1.5,2]) {
        const lab = makeLab(Triples, Faces, reference(a));
        const run = makeFlow(lab, lab.initial, guard);
        while (run.next()) {}
        const end = run.history.at(-1);
        console.log(JSON.stringify({
          a, guard, steps: run.history.length-1, reason: run.reason,
          start: lab.initial.energy, end: end.energy, edgeRatio: end.minEdge/end.diameter,
          shortest: edgeInfo(end,Faces).map(i=>Triples[i].join("")),
          areaRatio: end.minArea/end.diameter**2, margin: end.margin, closestPlanes: end.closestPlanes, defects: end.K
        }));
      }
    }
  }
}
