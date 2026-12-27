// blind-planes-v1, fixed bound 64. One independent stream per trial.
inline void draw7(ulong seed, ulong trial, __private int *coeff) {
    const ulong gamma7 = 0x9e3779b97f4a7c15UL;
    ulong state = seed + gamma7 * ((trial - 1UL) << 16);
    for (int i = 0; i < 28; i++) {
        uint x;
        do {
            state += gamma7;
            ulong z = state;
            z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9UL;
            z = (z ^ (z >> 27)) * 0x94d049bb133111ebUL;
            x = (uint)((z ^ (z >> 31)) >> 32);
        } while (x < ((0U - 129U) % 129U));
        coeff[i] = (int)(x % 129U) - 64;
    }
}

// Use the first nonconstant coordinate on each intersection line, just
// like prepareLine. If two points on it coincide, four planes concur.
// Only one numerator per point is needed. It and its denominator are at
// most 6*64^3 in magnitude. Compare fractions with signed 64-bit products.
inline int prepare7(__private const int *coeff, __private uchar *ord) {
    for (int f = 0; f < 6; f++) {
        const int4 a = vload4(f, coeff);
        for (int g = f + 1; g < 7; g++) {
            const int4 b = vload4(g, coeff);
            const int3 d = a.yzx * b.zxy - a.zxy * b.yzx;
            const int3 m = a.w * b.xyz - b.w * a.xyz;
            const int3 u = d.x != 0 ? (int3)(0, -m.z, m.y)
                         : d.y != 0 ? (int3)(m.z, 0, -m.x)
                                    : (int3)(-m.y, m.x, 0);
            const int e = d.x != 0 ? d.x : (d.y != 0 ? d.y : d.z);
            int num[5], den[5], rank[5];
            #pragma unroll
            for (int k = 0; k < 5; k++) {
                int h = k + (k >= f);
                h += (h >= g);
                const int4 c = vload4(h, coeff);
                const int w = d.x*c.x + d.y*c.y + d.z*c.z;
                if (w == 0) return 0;
                const int x = u.x*c.x + u.y*c.y + u.z*c.z + e*c.w;
                num[k] = w < 0 ? -x : x;
                den[k] = w < 0 ? -w : w;
                rank[k] = 0;
            }
            #pragma unroll
            for (int i = 0; i < 4; i++) {
                #pragma unroll
                for (int j = i + 1; j < 5; j++) {
                    const long lhs = (long)num[i] * den[j];
                    const long rhs = (long)num[j] * den[i];
                    if (lhs == rhs) return 0;
                    rank[i] += (lhs > rhs);
                    rank[j] += (lhs < rhs);
                }
            }
            #pragma unroll
            for (int k = 0; k < 5; k++) {
                int h = k + (k >= f);
                h += (h >= g);
                ord[(f*7 + g)*5 + rank[k]] = (uchar)h;
                ord[(g*7 + f)*5 + rank[k]] = (uchar)h;
            }
        }
    }
    return 1;
}
