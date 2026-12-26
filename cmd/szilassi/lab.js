// The starting model has already passed the exact checks in geometry.go.
// Stay in its determinant sign class, allowing for floating-point roundoff.
function makeLab(triples, faces, initialPlanes) {
  "use strict";
  const eps = 1e-9;
  const dot = (a,b) => a[0]*b[0] + a[1]*b[1] + a[2]*b[2];
  const sub = (a,b) => [a[0]-b[0], a[1]-b[1], a[2]-b[2]];
  const cross = (a,b) => [
    a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]
  ];
  function normalize(p) {
    const length = Math.hypot(p[0], p[1], p[2]);
    return p.map(x => x / length);
  }

  // A vertex and a fourth plane represent a quartet. In scheme A all 35
  // occur this way. Keep one fixed ordering per quartet for sign comparisons.
  const seen = new Set();
  const fourth = triples.map(([i,j,k]) => faces.map((_,f) => f).filter(f => {
    if (f === i || f === j || f === k) return false;
    const mask = (1<<i) | (1<<j) | (1<<k) | (1<<f);
    if (seen.has(mask)) return false;
    seen.add(mask);
    return true;
  }));
  if (seen.size !== 35) throw new Error("Incomplete Szilassi scheme");
  const neighbors = faces.map((face,f) => face.map((v,j) => {
    const next = triples[face[(j+1)%face.length]];
    return triples[v].find(i => i !== f && next.includes(i));
  }));
  const signs = [];
  function build(planes, first = false) {
    const vertices = [];
    let minDet = Infinity, minQuartet = Infinity, index = 0;
    let tripleIndex, quartetIndex, fourthPlane;
    for (let v = 0; v < triples.length; v++) {
      const [i,j,k] = triples[v];
      const a = planes[i], b = planes[j], c = planes[k];
      const bc = cross(b,c), ca = cross(c,a), ab = cross(a,b);
      const det = dot(a,bc);
      if (first) signs[index] = Math.sign(det);
      if (!(det * signs[index++] > eps)) return null;
      if (Math.abs(det) < minDet) {
        minDet = Math.abs(det);
        tripleIndex = v;
      }
      // Cramer's numerators. Evaluate the 4-row determinants before division.
      const p = [0,1,2].map(d => a[3]*bc[d] + b[3]*ca[d] + c[3]*ab[d]);
      for (const f of fourth[v]) {
        const q = dot(planes[f],p) - planes[f][3]*det;
        if (first) signs[index] = Math.sign(q);
        if (!(q * signs[index++] > 0)) return null;
        if (Math.abs(q) < minQuartet) {
          minQuartet = Math.abs(q);
          quartetIndex = v;
          fourthPlane = f;
        }
      }
      vertices.push([p[0]/det, p[1]/det, p[2]/det]);
    }

    let span2 = 0;
    for (let i = 0; i < vertices.length; i++) {
      for (let j = 0; j < i; j++) {
        const d = sub(vertices[i],vertices[j]);
        span2 = Math.max(span2, dot(d,d));
      }
    }
    const diameter = Math.sqrt(span2);
    const margin = Math.min(minDet, minQuartet / diameter);
    if (!(diameter > 0 && margin > eps)) return null;
    // Large translations can cause cancellation in the last column.
    for (const p of planes) {
      if (minQuartet <= 128 * Number.EPSILON * Math.abs(p[3])) return null;
    }

    const K = vertices.map(() => 2*Math.PI);
    let minArea = Infinity, minEdge2 = Infinity;
    for (let f = 0; f < faces.length; f++) {
      const face = faces[f], n = planes[f];
      const origin = vertices[face[0]], directions = [];
      let twiceArea = 0;
      for (let j = 0; j < face.length; j++) {
        const p = vertices[face[j]], edge = sub(vertices[face[(j+1)%face.length]],p);
        minEdge2 = Math.min(minEdge2, dot(edge,edge));
        twiceArea += dot(n, cross(sub(p,origin),edge));
        // Even when an edge is short, normals give its direction without
        // subtraction of nearly coincident points. Use the edge for sign only.
        const dir = cross(n,planes[neighbors[f][j]]);
        const along = dot(dir,edge);
        if (along === 0) return null;
        directions.push(along > 0 ? dir : [-dir[0],-dir[1],-dir[2]]);
      }
      minArea = Math.min(minArea, Math.abs(twiceArea)/2);
      // A negative signed turn gives an interior angle greater than pi.
      const orientation = Math.sign(twiceArea);
      for (let j = 0; j < face.length; j++) {
        const a = directions[(j+face.length-1)%face.length], b = directions[j];
        const turn = Math.atan2(orientation * dot(n,cross(a,b)), dot(a,b));
        K[face[j]] -= Math.PI - turn;
      }
    }
    const minEdge = Math.sqrt(minEdge2);
    const energy = K.reduce((sum,k) => sum + k*k, 0);
    if (!(minEdge > 0 && minArea > 0 && Number.isFinite(energy))) return null;
    const closestPlanes = minDet <= minQuartet/diameter ? triples[tripleIndex].join("") :
      [...triples[quartetIndex], fourthPlane].sort().join("");
    return {planes, vertices, K, energy, minEdge, diameter, minArea, margin, closestPlanes};
  }

  function evaluate(planes) {
    if (!Array.isArray(planes) || planes.length !== faces.length ||
        planes.some(p => !Array.isArray(p) || p.length !== 4 || !p.every(Number.isFinite))) return null;
    return build(planes.map(normalize));
  }

  function move(state, i, u, v, h = 0) {
    if (!Number.isInteger(i) || !faces[i] || !Number.isFinite(h) ||
        !(Math.abs(u) < Math.PI/2 && Math.abs(v) < Math.PI/2)) return null;
    const planes = state.planes.slice(), n = planes[i];
    if (u === 0 && v === 0) {
      planes[i] = [n[0],n[1],n[2],n[3]+h];
    } else {
      const b1 = normalize(cross(Math.abs(n[2]) < .9 ? [0,0,1] : [0,1,0], n));
      const b2 = cross(n,b1);
      const x = Math.tan(u), y = Math.tan(v);
      const next = normalize([0,1,2].map(d => n[d] + x*b1[d] + y*b2[d]));
      const face = faces[i];
      const offset = face.reduce((s,j) => s + dot(next,state.vertices[j]), 0) / face.length;
      planes[i] = [...next, offset+h];
    }
    // Only one row changes. Each checked determinant is affine along the
    // segment between the two plane equations, so its sign stays fixed.
    return build(planes);
  }

  function step(state, scale, guard = 0) {
    if (!(scale > 0 && scale < Math.PI/2 && guard >= 0)) return null;
    let best = null;
    // Keep the first of symmetric moves that tie to floating-point accuracy.
    const tolerance = 1e-12 * Math.max(1,state.energy);
    // Pure offsets leave all face angles unchanged. Try both tilt axes.
    for (let i = 0; i < faces.length; i++) {
      for (const [u,v] of [[scale,0],[-scale,0],[0,scale],[0,-scale]]) {
        const next = move(state,i,u,v);
        if (next && next.minEdge / next.diameter >= guard &&
            next.energy < (best || state).energy - tolerance) best = next;
      }
    }
    return best;
  }

  const initial = build(initialPlanes.map(normalize), true);
  if (!initial) throw new Error("Degenerate initial planes");
  return {initial, evaluate, move, step};
}

if (typeof module !== "undefined") module.exports = makeLab;
