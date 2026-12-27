// Match the key used by patterns7. The order of the five crossings on
// the anchor fixes a permutation of labels. Rank it in lexicographic
// order, then encode the other lines up to reversal in these labels.
inline int find_layout(__private const uchar *ord, int f, __global const uint *keys) {
    int pivot = (f == 0);
    uint row[6], rev[7];
    row[0] = pivot;
    rev[pivot] = 0;
    uint rank = 0, used = 0;
    for (int k = 0; k < 5; k++) {
        uint g = ord[(7*f + pivot)*5 + k];
        row[k+1] = g;
        rev[g] = k + 1;
        uint a = g - (g > f) - 1;
        uint s = (1u << a) - 1u;
        rank = rank*(5-k) + (a - popcount(s & used));
        used |= 1u << a;
    }
    uint want[5], h = 0;
    for (int k = 1; k <= 5; k++) {
        uint a = 0, b = 0;
        #pragma unroll
        for (int j = 0; j < 5; j++) {
            uint x = rev[ord[(7*f + row[k])*5 + j]];
            a = a*8 + x;
            b = (b >> 3) | (x << 12);
        }
        want[k-1] = min(a, b);
        h = h*16777619u + want[k-1];
    }
    // Hash collisions are resolved by comparing all five rows.
    for (uint step = 0; step < ATLAS_SLOTS; step++) {
        __global const uint *slot = keys + 6*((h + step) & (ATLAS_SLOTS-1));
        if (!slot[5]) return -1;
        if (slot[0] == want[0] && slot[1] == want[1] && slot[2] == want[2] &&
            slot[3] == want[3] && slot[4] == want[4])
            return (int)((slot[5]-1)*VARIANTS + rank);
    }
    return -1;
}

__kernel void search(ulong seed, ulong start, uint n, uint debug, uint stage, uint limit,
                     __global const uint *keys, __global const ulong *records,
                     __global const uchar *offsets, __global const ulong *lift,
                     __global uint *variants, __global uint *states, __global int *trace) {
    // One lane draws a trial. In trace mode export even degenerate inputs.
    if (stage == 0) {
        uint i = get_global_id(0);
        if (i >= n) return;
        int coeff[28];
        uchar ord[245];
        draw7(seed, start+i, coeff);
        if (debug) {
            for (uint j = 0; j < 28; j++) trace[i*28+j] = coeff[j];
        }
        __global uint *a = variants + i*7;
        if (!prepare7(coeff, ord)) {
            a[0] = 0xffffffffu;
            states[i] = 0;
            return;
        }
        for (int f = 0; f < 7; f++) {
            int variant = find_layout(ord, f, keys);
            if (variant < 0) {
                a[0] = 0xffffffffu;
                states[i] = 3;
                return;
            }
            a[f] = variant;
        }
        states[i] = 1;
        return;
    }
    // One work group splits all possibilities for face zero. Only the
    // immutable sentinel is read here. Atomic maximum combines any
    // candidate (2) or unfinished search (4) across lanes. Either code
    // replays the whole trial in the ordinary CPU solver.
    uint i = get_group_id(0);
    if (i >= n) return;
    __global const uint *a = variants + i*7;
    if (a[0] == 0xffffffffu) return;
    uint work = 0;
    const ulong v0 = 0, g0 = 0, c0 = 0;
    // DEPTH_LOOPS
}
