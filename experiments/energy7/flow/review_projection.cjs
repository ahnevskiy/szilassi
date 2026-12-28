// Independent floating-point control in the actual Szilassi lab.
// Usage: node <path>/review_projection.cjs [szilassi-root]
const assert = require("node:assert/strict");
const path = require("node:path");
const root = path.resolve(process.argv[2] || ".");
const report = require("./projected.json");
const {schemeA: {Triples,Faces}, reference} = require(path.join(root,"cmd/szilassi/flow.js"));
const makeLab = require(path.join(root,"cmd/szilassi/lab.js"));
const initial = reference(2);
const lab = makeLab(Triples, Faces, initial);
const ix = Object.fromEntries(Triples.map((t,i) => [t.join(""), i]));
const mid = bounds => (Number(bounds[0])+Number(bounds[1]))/2;

for (const name of ["projection_l2", "projection_linf"]) {
    const data = report[name];
    const p = data.plane_rates_c_minus_normal.map(mid);
    function at(t) {
        const planes = initial.map((row, f) => {
            const out = row.slice();
            const fixed = row.findIndex(z=>z!==0);
            let j = 3*f;
            out[3] += t*p[j++];
            for (let k=0;k<3;k++) if (k!==fixed) out[k] -= t*p[j++];
            return out;
        });
        const state = lab.evaluate(planes);
        assert.ok(state);
        const logs = report.edge_order.map(([i,j]) =>
            Math.log(Math.hypot(...state.vertices[ix[i]].map((x,k)=>x-state.vertices[ix[j]][k]))));
        return {...state, logs};
    }
    const test = h => {
        const plus = at(h), minus = at(-h);
        assert.ok(plus.energy > lab.initial.energy && minus.energy < lab.initial.energy);
        const slope = (plus.energy-minus.energy)/(2*h);
        const error = Math.max(...plus.logs.map((x,i) =>
            Math.abs((x-minus.logs[i])/(2*h)-mid(data.realized_log_rates[i]))));
        const perNode = Math.max(...Object.keys(ix).map(v =>
            Math.abs((plus.K[ix[v]]-minus.K[ix[v]])/(2*h)-mid(data.defect_derivative[v]))));
        console.log(name,"h",h,"dE",slope,"max errors in log lengths and K",error,perNode);
        assert.ok(Math.abs(slope-mid(data.energy_derivative)) < 5e-5);
        assert.ok(error < 5e-6 && perNode < 5e-6);
    };
    test(1e-6);
    test(1e-7);
}

// For the internal flow change the intrinsic lengths directly, including
// each diagonal, and reconstruct angles by the Euclidean cosine rule.
const X = lab.initial.vertices, K = lab.initial.K;
const sub = (a,b) => a.map((x,i) => x-b[i]);
const dot = (a,b) => a.reduce((s,x,i)=>s+x*b[i],0);
const cross = (a,b) => a.map((x,i)=>a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3]);
function choices(face,normal) {
    if (face.length===2) return [[]];
    const result = [];
    for (let k=1;k+1<face.length;k++) {
        const [i,j,l] = [face[0],face[k],face.at(-1)];
        if (dot(normal,cross(sub(X[j],X[i]),sub(X[l],X[i])))<=0) continue;
        const left=choices(face.slice(0,k+1),normal);
        const right=choices(face.slice(k),normal);
        for (const a of left) for (const b of right) result.push([...a,...b,[i,j,l]]);
    }
    return result;
}
let configurations = [[]];
for (const face of Faces) {
    const n=[0,0,0];
    face.forEach((v,k) => {
        const z=cross(X[v],X[face[(k+1)%6]]);
        z.forEach((x,i)=>n[i]+=x);
    });
    const all=choices(face,n);
    configurations = configurations.flatMap(old=>all.map(t=>[...old,...t]));
}
assert.equal(configurations.length,224);
function metricEnergy(triangles,h) {
    const curv = K.map(()=>2*Math.PI);
    const length=(i,j)=>Math.hypot(...sub(X[i],X[j]))*Math.exp(-h*(K[i]+K[j])/2);
    for (const tri of triangles) {
        assert.equal(tri.length,3);
        for (let k=0;k<3;k++) {
            const i=tri[k], j=tri[(k+1)%3], l=tri[(k+2)%3];
            const a=length(j,l), b=length(i,l), c=length(i,j);
            curv[i]-=Math.acos((b*b+c*c-a*a)/(2*b*c));
        }
    }
    return dot(curv,curv);
}
const h=1e-7;
const slopes=configurations.map(t=>(metricEnergy(t,h)-metricEnergy(t,-h))/(2*h));
const intrinsic=report.intrinsic_including_diagonals;
console.log("Internal metric", slopes.length,"min",Math.min(...slopes),"max",Math.max(...slopes));
assert.ok(Math.abs(Math.min(...slopes)-mid(intrinsic.minimum_energy_derivative))<0.01);
assert.ok(Math.abs(Math.max(...slopes)-mid(intrinsic.maximum_energy_derivative))<0.01);
