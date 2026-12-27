// The same necessary conditions as cells.go, with a different traversal.
// Signs name open cells. A bit in a cell set names a bounded cell, and a
// bit in a vertex set names one of the 56 intersections of three planes.
typedef struct {
    ulong possible[256], corners[35], face[8], touch[8];
    uchar signs[35], id[256], positive[56], labels[56], pair[28], order[28][6], gap[28][5];
} Geometry;
typedef char fits_geometry[sizeof(Geometry) <= GEOM_BYTES ? 1 : -1];

inline uint low(ulong m) { return 63u - (uint)clz(m & -m); }
inline uint first(uint m) { return 31u - clz(m & -m); }
inline uint pair_number(uint a, uint b) {
    uint i=min(a,b), j=max(a,b);
    return j*(j-1)/2 + i;
}
inline uint triple_number(uint a, uint b, uint c) {
    uint i=min(min(a,b),c), k=max(max(a,b),c), j=a+b+c-i-k;
    return k*(k-1)*(k-2)/6 + pair_number(i,j);
}
inline uint pair_mask(uint x) {
    uint b=1;
    while (x >= b) x-=b++;
    return (1u<<x)|(1u<<b);
}
inline uint triple_mask(uint x) {
    uint c=2;
    while (x >= c*(c-1)/2) { x-=c*(c-1)/2; ++c; }
    return pair_mask(x)|(1u<<c);
}
inline int det(int3 a, int3 b, int3 c) {
    int3 d=b.yzx*c.zxy-b.zxy*c.yzx;
    return a.x*d.x+a.y*d.y+a.z*d.z;
}
inline int4 intersection(int4 a, int4 b, int4 c) {
    // At bound 64, determinants are at most 6*64^3. Testing a fourth
    // equation takes at most 24*64^4. Both fit in signed 32 bits.
    int4 p=(int4)(det(a.wyz,b.wyz,c.wyz),det(a.xwz,b.xwz,c.xwz),
                  det(a.xyw,b.xyw,c.xyw),det(a.xyz,b.xyz,c.xyz));
    return p.w < 0 ? -p : p;
}
inline int4 draw_plane(__private ulong *state) {
    int a[4];
    for(int k=0;k<4;++k) {
        uint x;
        do {
            *state += 0x9e3779b97f4a7c15UL;
            ulong z=*state;
            z=(z^(z>>30))*0xbf58476d1ce4e5b9UL;
            z=(z^(z>>27))*0x94d049bb133111ebUL;
            x=(uint)((z^(z>>31))>>32);
        } while (x < ((0u-129u)%129u));
        a[k]=(int)(x%129u)-64;
    }
    return vload4(0,a);
}

typedef struct {
    int4 planes[8], xyz[56];
    uint tags[256], positive[56], label[56], signs[35], exterior[58];
    uint degenerate, bounded, outside;
} Scratch;

// A work-group of 256 prepares a single trial. Each triple and each pair
// owns its own record. Atomic tags collect the cells incident to the
// triples (1) and the two unbounded rays on every intersection line (2).
inline void prepare8(ulong seed, ulong trial, uint mode, __global int4 *coeff,
                     __global Geometry *g, __global uint *status, __local Scratch *s) {
    const uint t=get_local_id(0);
    if(!t) {
        s->degenerate=s->bounded=s->outside=0;
        ulong state=seed+0x9e3779b97f4a7c15UL*((trial-1UL)<<16);
        for(int i=0;i<8;i++) {
            // Mode 2 supplies explicit regression fixtures in device tests.
            int4 p=mode==2 ? coeff[i] : draw_plane(&state);
            s->planes[i]=p;
            if(mode==1) coeff[i]=p;
        }
    }
    s->tags[t]=0;
    g->id[t]=35; // absent/exterior sentinel
    g->possible[t]=0;
    barrier(CLK_LOCAL_MEM_FENCE);
    if(t<56) {
        uint m=triple_mask(t), a=first(m), b=first(m&(m-1)), c=31u-clz(m);
        int4 p=intersection(s->planes[a],s->planes[b],s->planes[c]);
        uint pos=0, bad=(p.w==0);
        for(uint i=0;i<8;i++) if(!(m&(1u<<i))) {
            int4 r=s->planes[i]*p;
            int side=r.x+r.y+r.z-r.w;
            bad |= (side==0);
            pos |= (side>0) << i;
        }
        if(bad) atomic_or(&s->degenerate,1u);
        s->xyz[t]=p;
        s->positive[t]=g->positive[t]=pos;
        s->label[t]=g->labels[t]=m;
        for(uint sub=m;;sub=(sub-1)&m) {
            atomic_or(s->tags+(pos|sub),1u);
            if(!sub) break;
        }
    }
    barrier(CLK_LOCAL_MEM_FENCE);
    if(s->degenerate) {
        if(!t) *status=0u;
        return;
    }
    if(t<28) {
        uint both=pair_mask(t), f=first(both), h=31u-clz(both);
        uint rest=255u^both, line[6];
        int3 a=s->planes[f].xyz,b=s->planes[h].xyz;
        int3 dir=a.yzx*b.zxy-a.zxy*b.yzx;
        int axis=dir.x ? 0 : (dir.y ? 1 : 2);
        // Any nonconstant coordinate gives the same order up to reversal.
        for(int i=0;i<6;i++) {
            uint v=triple_number(f,h,first(rest));
            rest&=rest-1;
            int4 x=s->xyz[v];
            int j=i;
            while(j>0) {
                int4 y=s->xyz[line[j-1]];
                if((long)y[axis]*x.w < (long)x[axis]*y.w) break;
                line[j]=line[j-1];
                --j;
            }
            line[j]=v;
        }
        g->pair[t]=both;
        for(int j=0;j<6;j++) g->order[t][j]=line[j];
        for(int j=0;j<5;j++) {
            uint v=line[j], w=line[j+1];
            g->gap[t][j]=s->positive[v]|(s->label[v]&s->positive[w]);
        }
        for(int j=0;j<=5;j+=5) {
            uint v=line[j], w=line[j==0 ? 1 : 4];
            uint x=s->positive[v]|(s->label[v]&~both&~s->positive[w]);
            for(uint sub=both;;sub=(sub-1)&both) {
                atomic_or(s->tags+(x|sub),2u);
                if(!sub) break;
            }
        }
    }
    barrier(CLK_LOCAL_MEM_FENCE);
    // Number cells in sign order so even the DFS work limit and CPU
    // fallback set are independent of work-item scheduling.
    uint bounded=0, outside=0;
    for(uint j=0;j<t;j++) {
        bounded+=(s->tags[j]==1);
        outside+=((s->tags[j]&2)!=0);
    }
    if((s->tags[t]&2) && outside<58) s->exterior[outside]=t;
    if(s->tags[t]==1 && bounded<35) {
        s->signs[bounded]=g->signs[bounded]=t;
        g->id[t]=bounded;
    }
    if(t==255) {
        s->bounded=bounded+(s->tags[t]==1);
        s->outside=outside+((s->tags[t]&2)!=0);
    }
    barrier(CLK_LOCAL_MEM_FENCE);
    if(s->bounded!=35 || s->outside!=58) {
        if(!t) *status=3u;
        return;
    }
    if(!t) *status=1u;
    if(t<35) {
        ulong corners=0;
        for(uint v=0;v<56;v++)
            if((s->signs[t]&~s->label[v])==s->positive[v]) corners|=1UL<<v;
        g->corners[t]=corners;
    }
    barrier(CLK_GLOBAL_MEM_FENCE);
    if(t<8) {
        ulong face=0, touch=0;
        for(uint v=0;v<56;v++) if(s->label[v]&(1u<<t)) face|=1UL<<v;
        for(uint j=0;j<35;j++) if(g->corners[j]&face) touch|=1UL<<j;
        g->face[t]=face;
        g->touch[t]=touch;
    }
    // A generic path that crosses planes only toward the chosen interior
    // cannot leave the solid. Hence occupied x cannot reach any exterior e.
    ulong possible=0;
    for(uint b=0;b<35;b++) {
        uint x=s->signs[b], invalid=0;
        for(uint j=0;j<58;j++) {
            uint e=s->exterior[j];
            invalid |= (((x^e)&(t^e))==0);
        }
        if(!invalid) possible|=1UL<<b;
    }
    g->possible[t]=possible;
}

// For a fully determined face, parity of the eight adjoining cells
// selects the true vertices. Require one cycle of the forced pairings.
inline int cycle8(__global const Geometry *g, uint f, ulong occupied) {
    ulong verts=0;
    for(ulong m=occupied;m;m&=m-1) verts^=g->corners[low(m)];
    verts&=g->face[f];
    uint n=(uint)popcount(verts);
    if(n<7) return 0;
    uint start=low(verts), v=start, h=first(g->labels[v] & ~(1u<<f));
    for(uint step=0;step<n;step++) {
        uint line=pair_number(f,h), prev=0, next=56;
        int open=0;
        #pragma unroll
        for(uint k=0;k<6;k++) {
            uint w=g->order[line][k];
            if(!(verts&(1UL<<w))) continue;
            if(open && prev==v) next=w;
            if(open && w==v) next=prev;
            prev=w;
            open=!open;
        }
        if(next>=56) return 0;
        if(next==start) return step+1==n;
        v=next;
        h=first(g->labels[v] & ~((1u<<f)|(1u<<h)));
    }
    return 0;
}

typedef struct {
    ulong inward[36], outward[36];
    ulong yes[35], no[35], changed[35];
    uint choice;
} Search;

inline void explore8(uint o, __global const Geometry *g, __global uint *status,
                     uint limit, __local Search *s) {
    const uint t=get_local_id(0);
    const ulong possible=g->possible[o];
    if(!possible) return;
    for(uint i=t;i<36;i+=32) {
        ulong up=0, down=0;
        if(possible&(1UL<<i)) {
            uint x=g->signs[i];
            for(ulong m=possible;m;m&=m-1) {
                uint j=low(m), y=g->signs[j];
                if(!((y^x)&(y^o))) up |= 1UL<<j;
                if(!((y^x)&(x^o))) down |= 1UL<<j;
            }
        }
        s->inward[i]=up;
        s->outward[i]=down;
    }
    barrier(CLK_LOCAL_MEM_FENCE);

    // One lane per pair. Its five gaps each admit a convex or reflex
    // witness. Occupied cells force all inward successors; empty cells
    // force all outward predecessors. Zero 'plus' denotes no witness.
    ulong plus[10], minus[10];
    if(t<28) {
        uint both=g->pair[t], a=both&-both, b=both^a;
        #pragma unroll
        for(uint j=0;j<5;j++) {
            uint top=g->gap[t][j]|(both&o);
            uint p=g->id[top], u=g->id[top^a], v=g->id[top^b], q=g->id[top^both];
            plus[2*j]=s->inward[p];
            minus[2*j]=s->outward[u]|s->outward[v];
            plus[2*j+1]=(s->inward[p] && s->inward[u] && s->inward[v]) ?
                (s->inward[u]|s->inward[v]) : 0;
            minus[2*j+1]=s->outward[q];
        }
    }

    // Forbid the majority function on a triple's octants. It would
    // create six edge rays at a trivalent vertex (see cells.go).
    ulong high[2], lower[2];
    #pragma unroll
    for(uint k=0;k<2;k++) {
        uint v=t+32*k;
        ulong p=0, q=0;
        if(v<56) {
            uint m=g->labels[v], top=g->positive[v]|(m&o);
            for(uint j=m;j;j&=j-1) {
                uint bit=j&-j;
                p|=1UL<<g->id[top^bit];
                q|=1UL<<g->id[top^m^bit];
            }
        }
        high[k]=(popcount(p&possible)==3) ? p : ~0UL;
        lower[k]=q&possible;
    }
    const ulong touch=t<8 ? g->touch[t]&possible : 0;
    ulong yes=0, no=0, changed=~0UL;
    uint depth=0;
    for(uint work=0;work<limit;work++) {
        if(!t) s->choice=~0u;
        barrier(CLK_LOCAL_MEM_FENCE);
        const ulong free=possible & ~(yes|no);
        uint pick=~0u;
        if(t<28) {
            uint count=0;
            ulong mustYes=~0UL, mustNo=~0UL, split=0;
            #pragma unroll
            for(uint k=0;k<10;k++) {
                ulong p=plus[k], q=minus[k];
                if(!p || ((p&no)|(q&yes))) continue;
                mustYes&=p;
                mustNo&=q;
                split|=p|q;
                count++;
            }
            if(!count) pick=0;
            else if(mustYes&free) pick=64u+low(mustYes&free);
            else if(mustNo&free) pick=128u+low(mustNo&free);
            else if(split&free) pick=256u+64u*count+low(split&free);
        }
        #pragma unroll
        for(int k=0;k<2;k++)
            if(!((high[k]&~yes)|(lower[k]&~no))) pick=0;
        if(t<8) {
            if(touch&free) {
                // Prefer finishing a face having few undecided cells.
                pick=min(pick,256u+64u*(uint)popcount(touch&free)+low(touch&free));
            } else if((touch&changed || !touch) && !cycle8(g,t,touch&yes)) {
                pick=0;
            }
        }
        atomic_min(&s->choice,pick);
        barrier(CLK_LOCAL_MEM_FENCE);
        uint choice=s->choice;
        barrier(CLK_LOCAL_MEM_FENCE);
        if(!choice) {
            if(!depth) return;
            depth--;
            yes=s->yes[depth];
            no=s->no[depth];
            changed=s->changed[depth];
            barrier(CLK_LOCAL_MEM_FENCE);
            continue;
        }
        if(!free) {
            if(!t) atomic_max(status,2u);
            return;
        }
        uint i=choice==~0u ? low(free) : (choice&63u);
        // Keep both alternatives unless all surviving witnesses of a
        // compulsory pair agree. Each split fixes one new bit, so the
        // stack cannot exceed 35 entries.
        if(choice>=256u) {
            if(!t) {
                s->yes[depth]=yes;
                s->no[depth]=no|s->outward[i];
                s->changed[depth]=free&s->outward[i];
            }
            depth++;
        }
        if(choice>=128u && choice<256u) {
            changed=free&s->outward[i];
            no|=changed;
        } else {
            changed=free&s->inward[i];
            yes|=changed;
        }
    }
    if(!t) atomic_max(status,4u);
}

__kernel void search(ulong seed, ulong start, uint offset, uint mode, uint stage, uint limit,
                     __global Geometry *geo, __global uint *states, __global int4 *coeff) {
    __local union { Scratch setup; Search search; } scratch;
    uint group=get_group_id(0);
    if(!stage) {
        uint i=offset+group;
        prepare8(seed,start+i,mode,coeff+8*i,geo+group,states+i,&scratch.setup);
    } else {
        uint i=group>>8;
        explore8(group&255u,geo+i,states+offset+i,limit,&scratch.search);
    }
}
