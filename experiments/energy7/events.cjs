"use strict";
// Recheck the terminal states with both a common test basis and the
// very same direction basis as the optimization. No search decisions.
const path=require('node:path'),fs=require('node:fs'),assert=require('node:assert/strict');
const use=s=>require(path.resolve(process.cwd(),s));
const {reference}=use("cmd/szilassi/flow.js");
const labFactory=use("cmd/szilassi/lab.js");
const {group,labels,T,F}=use("experiments/evolution/geometry.js");
const {directions,levels}=use("experiments/evolution/search.js");
const {proposed,firstRoot}=use("experiments/evolution/boundary.js");
const grid=require('./grid.json');
const rows=[];
for(const r of grid.rows.filter(r=>!r.paired)){
 const lab=labFactory(T,F,reference(r.a));
 const state=lab.evaluate(r.planes);
 // Keep exact stored coefficients of each IEEE plane to recover the
 // proposal, because evaluate() normalizes them a second time.
 Object.assign(state,{planes:r.planes,vertices:r.vertices,energy:r.final.E});
 let small=r.start;
 while(small/2>=levels.at(-1))small/=2;
 for(const scale of [small,.02]){
  for(let i=0;i<7;i++)for(let [u,v] of directions(scale,r.angle)){
   const q=lab.move(state,i,u,v);
   const event=q?null:firstRoot(state,i,proposed(state,i,u,v));
   let kind=q?(q.energy<state.energy-1e-12*state.energy?'improve':'noImprovement'):(event?event.type:'numerical');
   if(scale===small) assert.notEqual(kind,'improve');
   rows.push({index:r.index,scale,i,u,v,kind,event})
  }
 }
}
const dk=grid.comparison.map(c=>Math.min(...group.map(p=>Math.max(...grid.rows[c.from].K.map((v,j)=>Math.abs(v-grid.rows[c.to].K[p.vertices[j]]))))));
console.log('dK independent min/max',Math.min(...dk),Math.max(...dk));
fs.writeFileSync(path.join(__dirname,'events.json'),JSON.stringify({rows,dk},null,2)+'\n');
for(let fine of [false,true]){
 let k={};
 for(let row of rows.filter(z=>(z.scale<.01)===fine)){
  let key=row.kind+(row.event?' '+row.event.key:'');
  k[key]=(k[key]||0)+1;
 }
 console.log(fine?'fine':'coarse',k);
}
