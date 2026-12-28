"use strict";
// Replay Note 46 with the original evolution implementation and series label.
// Usage from the repository root: node experiments/energy7/grid.cjs
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const use=s=>require(path.resolve(process.cwd(),s));
const {reference}=use("cmd/szilassi/flow.js");
const {group,distance,distances,labels}=use("experiments/evolution/geometry.js");
const {trajectory,directions}=use("experiments/evolution/search.js");
const Mod=require('node:module');
const file=path.resolve('experiments/evolution/search.js'),copy=new Mod(file);
copy.filename=file;
const src=fs.readFileSync(file,'utf8');
assert.equal(src.split('history.length>1501').length,2);
copy._compile(src.replace('history.length>1501','history.length>20001'),file);
const extended=copy.exports.trajectory;
const {proposed,firstRoot}=use("experiments/evolution/boundary.js");
const historic=use("experiments/evolution/results.json");
const rows=[],checks=[],events=[],comparison=[];
function compare(a,b){
  const match=distance(distances(a),distances(b));
  const p=group.find(g=>g.faces===match.faces);
  const k=Math.max(...a.K.map((x,j)=>Math.abs(x-b.K[p.vertices[j]])));
  return {...match,k};
}
function diagnosis(r,index,scale){
  let s=r.end,counts={};
  for(let i=0;i<7;i++)for(let [u,v] of directions(scale)){
    const trial=r.lab.move(s,i,u,v);
    const root=trial?null:firstRoot(s,i,proposed(s,i,u,v));
    let reason=root?root.type:trial?(trial.energy<s.energy-1e-12*s.energy?'improve':'noImprovement'):'numerical';
    counts[reason]=(counts[reason]||0)+1;
    if(root)events.push({index,scale,i,u,v,...root});
  }
  assert.equal(Object.values(counts).reduce((x,y)=>x+y),28);
  return counts;
}
for(const prev of historic.baseline){
  const {a,guard}=prev;
  const r=trajectory(reference(a),{guard});
  const result={a,guard,snapshots:r.snapshots,final:r.final};
  assert.deepEqual(result,{a,guard,snapshots:prev.snapshots,final:prev.final});
  checks.push(result);
}
for (const paired of [false,true])for(const reverse of [false,true])for(const angleIndex of [0,1,2,3])
for (const start of [.01,.02,.04]){
  const ends=[];
  for(const a of [1,1.5,2]){
    const index=rows.length;
    const opt={guard:0,paired,reverse,angle:angleIndex*Math.PI/8,start};
    let r, extendedCap=false;
    try{r=trajectory(reference(a),opt)}catch(ex){
      if(ex.message!=='1500-step budget exceeded') throw ex;
      console.log('extended step cap',index,a,opt);
      extendedCap=true;
      try{r=extended(reference(a),opt)}catch(e){
        if(e.message!=='1500-step budget exceeded') throw e;
        rows.push({index,a,angleIndex,...opt,extendedCap,censored:true});continue;
      }
    }
    assert.ok(r.end && r.reason==='resolution');
    const {end,final,snapshots}=r;
    const row={index,a,angleIndex,...opt,extendedCap,snapshots,final,planes:end.planes,vertices:end.vertices,K:end.K};
    if(paired)assert.ok(final.halfTurnError<1e-11);
    if(!paired){
      row.coarse=diagnosis(r,index,.02);
      row.fine=diagnosis(r,index,r.lastScale);
    }
    for (const [j,b] of ends)comparison.push({from:j,to:index,...compare(b,end)});
    ends.push([index,end]);
    rows.push(row);
  }
  if(rows.length%24===0) console.log(rows.length);
}
assert.equal(checks.length,6);
assert.equal(rows.length,144);
assert.ok(comparison.length===144 || rows.some(r=>r.censored));
let obj={series:'energy-07-01',node:process.version,labels,checks,rows,comparison,events};
fs.writeFileSync(path.join(__dirname,'grid.json'),JSON.stringify(obj,null,2)+'\n');
console.log('historic',checks.length,'series',rows.length,'comparisons',comparison.length,'root events',events.length);
