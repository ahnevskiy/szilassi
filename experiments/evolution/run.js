"use strict";

const fs=require("node:fs");
const path=require("node:path");
const vm=require("node:vm");
const {reference}=require("../../cmd/szilassi/flow.js");
const {group,distances,distance,labels}=require("./geometry.js");
const {levels,trajectory,release}=require("./search.js");
const {diagnose}=require("./boundary.js");

function compare(a,b) {
  const match=distance(distances(a),distances(b));
  const p=group.find(g=>g.faces===match.faces);
  const deltaK=Math.max(...a.K.map((x,j)=>Math.abs(x-b.K[p.vertices[j]])));
  return {...match,deltaK};
}

function matrix(runs,k) {
  return runs.map(a=>runs.map(b=>distance(distances(a.states[k]),distances(b.states[k])).d));
}

function marginLab(eps) {
  const source=fs.readFileSync(require.resolve("../../cmd/szilassi/lab.js"),"utf8");
  const marker="const eps = 1e-9;";
  if (source.split(marker).length!==2) throw new Error("Check lab.js epsilon first");
  return vm.runInNewContext(source.replace(marker,"const eps = epsOverride;")+"\nmakeLab",
                            {epsOverride:eps, Math});
}

function experiment() {
  const starts=[1,1.5,2], runs=[], baseline=[], variants=[];
  for (const guard of [.02,0]) {
    for (const a of starts) {
      const r=trajectory(reference(a),{guard});
      runs.push(r);
      baseline.push({a,guard,snapshots:r.snapshots,final:r.final,
        fine:diagnose(r,guard,r.lastScale),coarse:diagnose(r,guard,.02),release:release(r,guard)});
    }
    const original=runs.at(-1);
    for (const change of [{reverse:true},{angle:Math.PI/4},{start:.01},{paired:true},
                          {eps:1e-7},{eps:1e-11}]) {
      const factory=change.eps ? marginLab(change.eps) : undefined;
      const r=trajectory(reference(2),{guard,...change},factory);
      variants.push({a:2,guard,change,steps:r.snapshots.at(-1).step,final:r.final,
                     versusOriginal:compare(r.end,original.end)});
    }
  }

  const solutions=require("../generator/solutions.json");
  const generated=[];
  for (const [series,index] of [["B",678],["C",65952]]) {
    const {planes}=solutions.find(x=>x.series===series && x.index===index);
    for (const guard of [.02,.01,0]) {
      const r=trajectory(planes,{guard});
      generated.push({series,index,guard,reason:r.reason,initial:r.initial,
        hull:r.H?.map(i=>labels[i]),snapshots:r.snapshots,final:r.final,
        versusFreeA2:r.end && compare(r.end,runs.at(-1).end)});
    }
  }

  const concentration=[];
  for (const [guard,area,volume] of [[.02,.01,.01],[.02,.02,.005],[.01,.001,.001]]) {
    for (const warm of [false,true]) {
      const planes=warm ? runs[2].end.planes : reference(2);
      const r=trajectory(planes,{guard,concentration:{area,volume}});
      concentration.push({guard,area,volume,warm,initial:r.initial.C,steps:r.snapshots.at(-1).step,
                          final:r.final,planes:r.end.planes});
    }
  }

  const matrices=levels.map((threshold,k)=>({threshold,d:matrix(runs,k)}));
  const freePairs=[];
  for (const [i,j] of [[3,4],[3,5],[4,5]]) {
    freePairs.push({a:starts[i-3],b:starts[j-3],...compare(runs[i].end,runs[j].end)});
  }
  return {automorphisms:group.length,baseline,matrices,freePairs,variants,generated,concentration};
}

if (require.main===module) {
  const data=JSON.stringify(experiment(),null,2)+"\n";
  if (process.argv[2]==="--write") fs.writeFileSync(path.join(__dirname,"results.json"),data);
  else process.stdout.write(data);
}
module.exports={experiment};
