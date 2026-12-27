// OpenCL C 1.2. The Go host supplies GRID, LEVELS and the two unrolled
// sections. Coordinates are <= 256, tilt indices are in [-128,128].
inline uint nextval(ulong *counter, uint n) {
    for (;;) {
        ulong x = (*counter)++ + 0x9e3779b97f4a7c15UL;
        x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9UL;
        x = (x ^ (x >> 27)) * 0x94d049bb133111ebUL;
        uint v = (uint)((x ^ (x >> 31)) >> 32);
        if (v >= (0u - n) % n) return v % n;
    }
}

inline int turn(int2 a, int2 b, int2 c) {
    int2 u = b - a, v = c - a;
    return u.x*v.y - u.y*v.x;
}

inline int inside(int2 a, int2 b, int2 p) {
    return all((min(a,b) <= p) & (p <= max(a,b)));
}

inline int crosses(int2 a, int2 b, int2 c, int2 d) {
    int x = turn(a,b,c), y = turn(a,b,d), u = turn(c,d,a), v = turn(c,d,b);
    // Multiplying two turns could overflow int on the 257 x 257 grid.
    if (x != 0 && y != 0 && u != 0 && v != 0)
        return ((x ^ y) & (u ^ v)) < 0;
    return ((x == 0) & inside(a,b,c)) | ((y == 0) & inside(a,b,d)) |
           ((u == 0) & inside(c,d,a)) | ((v == 0) & inside(c,d,b));
}

// Separate statements fix the draw order even when both draws reject words.
// Each vertex gets the same 64 chances as polygon.Hexagon.
#define APPEND_POINT(I, ACCEPT) {                    \
    int tries = 0;                                   \
    for (; tries < 64; ++tries) {                    \
        int x = nextval(counter, GRID);              \
        int y = nextval(counter, GRID);              \
        int2 t = (int2)(x,y);                        \
        if (ACCEPT) { q[I] = t; break; }             \
    }                                                \
    if (tries == 64) return 0;                       \
}

inline int hexagon(ulong *counter, int2 *q) {
// CONTOUR
    if (turn(q[4],q[5],q[0]) == 0 || turn(q[5],q[0],q[1]) == 0 ||
        crosses(q[5],q[0],q[1],q[2]) || crosses(q[5],q[0],q[2],q[3]) ||
        crosses(q[5],q[0],q[3],q[4])) return 0;
    int area = 0;
    #pragma unroll
    for (int i = 0; i < 6; i++) {
        int2 t = q[(i+5)%6];
        area += t.x*q[i].y - t.y*q[i].x;
    }
    if (area < 0) {
        int2 a = q[1], b = q[2];
        q[1] = q[5]; q[2] = q[4]; q[4] = b; q[5] = a;
    }
    return 1;
}

// Same integer rows as baseHex.lift. The 64-bit bounds in checkWithin
// cover both Cramer's determinants and all four terms of the side test.
inline long4 lift(int2 prev, int2 q, int k) {
    int a = q.y - prev.y, b = prev.x - q.x;
    return (long4)(6*a, 6*b, k*(int)max(abs(a),abs(b)), 6*(a*q.x + b*q.y));
}

inline long det(long3 a, long3 b, long3 c) {
    return a.x*(b.y*c.z - b.z*c.y) - a.y*(b.x*c.z - b.z*c.x) + a.z*(b.x*c.y - b.y*c.x);
}

inline long4 intersect3(long4 a, long4 b, long4 c) {
    return (long4)(det(a.wyz,b.wyz,c.wyz), det(a.xwz,b.xwz,c.xwz),
                   det(a.xyw,b.xyw,c.xyw), det(a.xyz,b.xyz,c.xyz));
}

// Store one sign per external face, correcting for the sign of W without
// changing the homogeneous point. A zero is reported after all W checks.
#define RECORD_SIDE(MASK, F) {                            \
    long4 row = p[F];                                     \
    long h = row.x*v.x + row.y*v.y + row.z*v.z - row.w*v.w; \
    incidence |= h == 0;                                  \
    MASK |= (uint)((h < 0) ^ (v.w < 0)) << F;             \
}

inline uint classify(int2 *q, int *k) {
    long4 p[7];
    p[0] = (long4)(0,0,1,0);
    #pragma unroll
    for (int i = 0; i < 6; ++i) p[i+1] = lift(q[(i+5)%6],q[i],k[i]);
    uint incidence = 0;
// GEOMETRY
    return 4;  // Candidate for the 21 filled-face tests on the CPU.
}

__kernel void search(uint base, uint n, ulong seedOffset, uint debug,
                     __global uint *counts, __global uint *ids, __global short *trace) {
    // Padded work-items must take both barriers, but produce no output.
    __local uint rejected[4];
    uint lane = get_local_id(0);
    if (lane < 4) rejected[lane] = 0;
    barrier(CLK_LOCAL_MEM_FENCE);
    size_t i = get_global_id(0);
    if (i < n) {
        uint id = base + (uint)i;
        ulong counter = ((ulong)id << 32) + seedOffset;
        int k[6];
        int2 q[6];
        #pragma unroll
        for (int j = 0; j < 6; ++j) k[j] = (int)nextval(&counter, LEVELS) - (int)(LEVELS / 2);
        uint outcome = hexagon(&counter, q) ? classify(q,k) : 0;
        if (outcome == 4) ids[atomic_inc(counts+4)] = id;
        else atomic_inc(rejected+outcome);
        if (debug) {
            __global short *row = trace + i*19;
            row[0] = (short)outcome;
            #pragma unroll
            for (int j = 0; j < 6; ++j) {
                row[1+j] = (short)k[j];
                row[7+2*j] = outcome ? (short)q[j].x : 0;
                row[8+2*j] = outcome ? (short)q[j].y : 0;
            }
        }
    }
    barrier(CLK_LOCAL_MEM_FENCE);
    if (lane < 4 && rejected[lane] != 0) atomic_add(counts+lane, rejected[lane]);
}
