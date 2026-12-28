"use strict";
// This program runs the original lab.step beyond the usual stopping
// resolution. Arithmetic and score tolerance are those of the browser.
const path=require('node:path'),fs=require('node:fs'),assert=require('node:assert/strict');
const use=s=>require(path.resolve(process.cwd(),s));
const {reference}=use("cmd/szilassi/flow.js");
const makeLab=use("cmd/szilassi/lab.js");
const {group,distance,distances,labels,T,F}=use("experiments/evolution/geometry.js");
const historic=use("experiments/evolution/results.json");
const source=fs.readFileSync(path.resolve('cmd/szilassi/lab.js'),'utf8');
const needle="const eps = 1e-9;";
assert.equal(source.split(needle).length,2);
function factory(eps){
 if(eps===1e-9)return makeLab;
 return Function("module",source.replace(needle,"const eps = "+eps+";")+"\nreturn makeLab;")(undefined)
}
function run(index,a,eps){
 const lab=factory(eps)(T,F,reference(a)),previous=historic.baseline.find(z=>z.a===a && z.guard===0);
 let scale=.02,state=lab.initial,trace=[],cuts=0,trials=0,base,minimum,first;
 while(scale>0){
   if(scale<1e-10 && !base){
    base={step:trace.length,E:state.energy,edge:state.minEdge/state.diameter,dist:distances(state),scale};
    if(eps===1e-9){
     assert.equal(base.step,previous.snapshots.at(-1).step);
     assert.equal(base.E,previous.final.E);
     assert.equal(base.edge,previous.final.edge)
    }
   }
   trials++;minimum=scale;
   const next=lab.step(state,scale,0);
   if(!next){cuts++;scale/=2;continue}
   assert.ok(next.energy<state.energy-1e-12*Math.max(1,state.energy));
   if(base && !first)first=scale;
   trace.push([cuts,scale,next.energy,next.margin]);
   state=next;
   if(trace.length>50000)throw Error('safety cap');
 }
 assert.equal(minimum,Number.MIN_VALUE);
 assert.equal(scale,0);assert.equal(cuts+trace.length,trials);
 const final={E:state.energy,edge:state.minEdge/state.diameter,margin:state.margin};
 console.log(index,eps,a,'cuts',cuts,'accepted',trace.length,'added',trace.length-base.step,'energy',final.E.toFixed(10));
 return {index,a,eps,base,first,final,planes:state.planes,K:state.K,cuts,trials,minimum,scale,trace};
}
const rows=[];
for(const eps of [1e-9,1e-7,1e-8,1e-10,1e-11,1e-12]){
 for(const a of [1,1.5,2])rows.push(run(rows.length,a,eps));
}
fs.writeFileSync(path.join(__dirname,'zero.json'),JSON.stringify({node:process.version,labels,rows})+'\n');
