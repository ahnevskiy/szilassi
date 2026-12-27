"use strict";

const makeLab = require("../../cmd/szilassi/lab.js");
const {makeFlow,edgeInfo} = require("../../cmd/szilassi/flow.js");
const {T,F,labels,distances,distance,group,hull,ratios,curvature} = require("./geometry.js");

const levels = [1e-4,1e-6,1e-8,1e-10];
const halfTurn = group.find(p => p.faces==="0456123");
const edgeOK = (s,guard) => s.minEdge/s.diameter >= guard;
const directions = (scale,angle=0) => {
  const x = Math.atan(Math.tan(scale)*Math.cos(angle));
  const y = Math.atan(Math.tan(scale)*Math.sin(angle));
  return [[x,y],[-x,-y],[-y,x],[y,-x]];
};

function quality(s,H) {
  return {
    E:s.energy,...ratios(s), ...curvature(s,H), margin:s.margin, closest:s.closestPlanes,
    shortest:edgeInfo(s,F).map(i => labels[i]).join("-"),
    halfTurnError:distance(distances(s),distances(s),[halfTurn]).d,
  };
}

function pairedMove(lab,s,i,u,v) {
  // Check a path changing one equation at a time. Only its final point
  // is a search iterate and subject to the geometric guard.
  const intermediate=lab.move(s,i,u,v);
  if (!intermediate) return null;
  const planes=intermediate.planes.slice();
  const [x,y,z,d] = planes[i];
  planes[i+3]=[-x,-y,z,d];
  return lab.evaluate(planes);
}

function customStep(lab,s,scale,H,{guard,angle,reverse,paired,concentration}) {
  const moves=(paired ? [1,2,3] : [0,1,2,3,4,5,6]).flatMap(i =>
    directions(scale,angle).map(([u,v]) => [i,u,v]));
  if (reverse) moves.reverse();
  const score=q => concentration ? -curvature(q,H).C : q.energy;
  const tol=1e-12*Math.max(1,Math.abs(score(s)));
  let best=null, value=score(s);
  for (const [i,u,v] of moves) {
    const next=paired ? pairedMove(lab,s,i,u,v) : lab.move(s,i,u,v);
    if (!next || !edgeOK(next,guard)) continue;
    if (concentration) {
      const r=ratios(next);
      if (r.area<concentration.area || r.volume<concentration.volume) continue;
    }
    const candidate=score(next);
    if (candidate<value-tol) { best=next; value=candidate; }
  }
  return best;
}

function trajectory(planes,options,factory=makeLab) {
  const lab=factory(T,F,planes);
  const H=hull(lab.initial);
  const {guard,angle,reverse,paired,concentration}=options;
  const history=[lab.initial], cuts=[];
  let scale=options.start || .02;
  const initial=quality(lab.initial,H);
  if (initial.edge<guard || (concentration &&
      (initial.area<concentration.area || initial.volume<concentration.volume))) {
    return {reason:"guard",initial};
  }
  const custom=angle || reverse || paired || concentration;
  for (const threshold of levels) {
    while (scale>=threshold) {
      const s=history.at(-1);
      const next=custom ? customStep(lab,s,scale,H,options) : lab.step(s,scale,guard);
      if (next) {
        history.push(next);
        if (history.length>1501) throw new Error("1500-step budget exceeded");
      } else scale/=2;
    }
    cuts.push(history.length-1);
  }
  // The six historical runs must match the browser at its stopping rule.
  if (!custom && !options.start) {
    const run=makeFlow(lab,lab.initial,guard);
    while (run.next()) {}
    if (run.reason!=="resolution" || run.history.length!==cuts[1]+1 ||
        run.history.some((s,j) => s.energy!==history[j].energy)) {
      throw new Error("Browser trajectory mismatch");
    }
  }
  const states=cuts.map(i => history[i]);
  const snapshots=cuts.map((step,k) => {
    const s=states[k], vec=distances(s);
    const tail=history.slice(step);
    const drift=Math.max(...tail.map(t => distance(vec,distances(t)).d));
    const defectDrift=Math.max(...tail.map(t =>
      Math.max(...t.K.map((x,j)=>Math.abs(x-s.K[j])))));
    return {threshold:levels[k],step,E:s.energy,edge:s.minEdge/s.diameter,margin:s.margin,
            drift,defectDrift};
  });
  const end=history.at(-1);
  return {reason:"resolution",initial,lab,H,states,snapshots,end,lastScale:scale*2,
          final:quality(end,H)};
}

// Release a constraint by a parallel offset. Only a strictly better
// *subsequent tilt* can win. The offset itself is neutral for the angles.
function release({lab,end:s},guard) {
  let best=null, restartGain=0;
  for (let scale=.02; scale>=1e-10; scale/=2) {
    const next=lab.step(s,scale,guard);
    if (next) restartGain=Math.max(restartGain,s.energy-next.energy);
  }
  for (const i of F.keys()) for (let j=2; j<=9; j++) for (const sign of [1,-1]) {
    const shift=sign*10**(-j);
    const q=lab.move(s,i,0,0,s.diameter*shift);
    if (!q || !edgeOK(q,guard)) continue;
    for (let scale=.02; scale>=1e-10; scale/=2) {
      const next=lab.step(q,scale,guard);
      if (!next) continue;
      if (!best || next.energy < best.E-1e-10) {
        best={plane:i,shift,scale,deltaK:Math.max(...q.K.map((x,j) => Math.abs(x-s.K[j]))),
              restartGain, before:s.energy, E:next.energy, gain:s.energy-next.energy,
              shiftedEdge:q.minEdge/q.diameter,shiftedMargin:q.margin};
      }
      break;
    }
  }
  return best;
}

module.exports={levels,directions,pairedMove,trajectory,release};
