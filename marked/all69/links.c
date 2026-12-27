/* Order 69. Local selections, boundary colourings, projections and exact families. */
#include <stdint.h>
#include <stdbool.h>
#include <stddef.h>
#include <stdlib.h>
#include <string.h>
#ifdef __BMI2__
#include <immintrin.h>
#endif
_Static_assert(sizeof(unsigned) == 4, "32-bit unsigned required");

#define MAX 13
#define BIT(i) (1u << (i))
#define BITS(t, p) for (unsigned t = (p); t; t &= t - 1)
static inline int id(unsigned p) { return __builtin_ctz(p); }
static inline int pop(unsigned p) { return __builtin_popcount(p); }
static int mx(int a, int b) { return a > b ? a : b; }
static int mn(int a, int b) { return a < b ? a : b; }
static inline void cs(int *x, int *y) {
    if (*x > *y) {
        int t = *x;
        *x = *y;
        *y = t;
    }
}

typedef struct {
    unsigned L[MAX], bare[MAX], full;
    int n, d[MAX], spare;
} Graph;

static void setup(Graph *g, const uint16_t *L, int n, int s) {
    g->full = BIT(n) - 1;
    g->spare = s - 1;
    g->n = n;
    for (int k = 0; k < n; k++) {
        g->L[k] = L[k];
        g->d[k] = pop(L[k]);
        g->bare[k] = 0;
        BITS(a, L[k]) if (!(L[k] & L[id(a)])) g->bare[k] |= BIT(id(a));
    }
}

/* Floor degrees at two. At a completed link these are actual degrees.
   During augmentation the criteria must persist under induced enlargement. */
static int cheap(const Graph *g, unsigned av, int n, int p, int q, int r, int high) {
    BITS(a, av) {
        int i = id(a), w = mx(2, g->d[i]);
        int x = p, y = q, z = r;
        if (w >= z) {
            x = y;
            y = z;
            z = w;
        } else if (w >= y) {
            x = y;
            y = w;
        } else
            x = mx(x, w);
        int h = high + (w >= 4);
        int b = g->spare + n - 2;
        if ((h >= 4) || (b >= 4) || (b == 3 && z >= 3) || (b == 2 && (y >= 3 || z >= 4)) ||
            (b == 1 && (x >= 3 || (y >= 3 && z >= 4) || z >= 6)) || (b == 0 && y >= 3 && z >= 6))
            return 1;
        if (cheap(g, (a & (a - 1)) & ~g->L[i], n + 1, x, y, z, h))
            return 1;
    }
    return 0;
}

/* See the drop table in RESERVES and the adjustments in SELECTION. */
static inline bool row(int x, int y, int z, int drops, bool pair, bool extra) {
    if (drops < 0)
        return false;
    cs(&x, &y);
    cs(&y, &z);
    cs(&x, &y);
    if (drops >= 4)
        return true;
    if (drops == 3)
        return z >= 3;
    if (drops == 2)
        return y >= 3 || z >= 4;
    if (drops == 1)
        return (y >= 3 && z >= 4) || (x >= 3 && (pair || extra));
    return (y >= 3 && z >= 6) || (pair && (x >= 4 || (x >= 3 && y >= 5)));
}

typedef struct {
    const Graph *g;
    int i, j, k, limit, di, dj, exchange;
    unsigned mask;
    bool pair;
} Task;

static inline bool enough(const Task *t, int d1, int d2, int d3, int ri, int rj, int rk, int nr) {
    int drops = t->g->spare + nr;
    if (drops < t->limit || drops < t->exchange)
        return false;
    int a = d1 - (d1 == 3 && ri), b = d2 - (d2 == 3 && rj), c = d3 - (d3 == 3 && rk);
    if (!row(a, b, c, drops, t->pair, nr == 1 && ((ri + rj + rk) & 1)))
        return false;
    for (int r = 1; r <= t->limit; r++) {
        int x = d1 + r + t->dj, y = d2 + r + t->di;
        if (!row(x - (x == 3), y - (y == 3), c, drops - r, t->pair, false))
            return false;
    }
    for (int r = 1; r <= t->exchange; r++) {
        int x = d1 + r, y = d2 + r;
        if (!row(x - (x == 3), y - (y == 3), c, drops - r, t->pair, false))
            return false;
    }
    return true;
}

/* Keep extra points from av. Avoid bare edges and triangles on the
   selected leaves together with the retained points. */
static int retain(const Task *t, unsigned R, unsigned av) {
    const Graph *g = t->g;
    const unsigned *L = g->L;
    int i = t->i, j = t->j, k = t->k;
    int ri = pop(R & L[i]), rj = pop(R & L[j]), rk = pop(R & L[k]);
    int d1 = g->d[i] - ri, d2 = g->d[j] - rj, d3 = g->d[k] - rk;
    if (d1 < 2 || d2 < 2 || d3 < 2)
        return 0;
    int nr = pop(R);
    if (enough(t, d1, d2, d3, ri, rj, rk, nr))
        return 1;
    if (!t->pair && nr == 1 && ri + rj + rk == 1) {
        int here = ri ? i : rj ? j : k;
        if (g->d[here] == 4) {
            unsigned rest = 0;
            BITS(b, t->mask ^ BIT(here)) rest |= L[id(b)];
            int x = d1, y = d2, z = d3;
            cs(&x, &y);
            cs(&y, &z);
            cs(&x, &y);
            bool use = g->spare == 0 ? ((y >= 4 && z >= 6) || (x >= 3 && z >= 4))
                                     : ((y >= 6) || (x >= 3 && y >= 4 && z >= 6));
            if ((L[id(R)] & L[here] & ~rest) && use)
                return 1;
        }
    }
    BITS(a, av) {
        int u = id(a);
        if (g->bare[u] & R)
            continue;
        unsigned adj = (R | t->mask) & L[u];
        bool tri = false;
        BITS(b, adj) if (L[id(b)] & adj) {
            tri = true;
            break;
        }
        if (!tri && retain(t, R | BIT(u), a & (a - 1)))
            return 1;
    }
    return 0;
}

static int choose_leaves(const Graph *g, const uint16_t *A, bool partial) {
    Task t = {0};
    t.g = g;
    for (int i = 0; i < g->n; i++)
        for (int j = i + 1; j < g->n; j++) {
            bool pair = (g->L[i] >> j) & 1;
            if (g->bare[i] & BIT(j))
                continue;
            t.i = i;
            t.j = j;
            t.pair = pair;
            t.di = t.dj = t.exchange = t.limit = 0;
            unsigned common = g->L[i] & g->L[j];
            unsigned adj = g->L[i] | g->L[j];
            if (pair) {
                int d = g->d[i], e = g->d[j], m = mx(d, e);
                int b = 7 - m;
                if (A) {
                    int di = d - pop(A[i]), dj = e - pop(A[j]);
                    t.di = di;
                    t.dj = dj;
                    b = mn(b, mn(7 - d - dj, 7 - e - di));
                    if (A[i] & BIT(j))
                        b = mn(b, 3 - pop(common));
                    if (d == 4 && e == 4 && di == 1 && dj == 1 && A[i] == A[j])
                        b = mn(b, 1);
                } else
                    b = mn(b, mx(3 - pop(common), 6 - m));
                t.limit = mx(0, b);
                int c = (d == 3 || (partial && d < 3)) + (e == 3 || (partial && e < 3));
                t.exchange = mx(0, mn(7 - m, c));
            }
            unsigned allow = g->full & ~adj;
            if (!pair)
                allow &= ~(BIT(j + 1) - 1);
            BITS(a, allow) {
                t.k = id(a);
                t.mask = BIT(i) | BIT(j) | BIT(t.k);
                unsigned pool = g->full & ~(t.mask | g->bare[i] | g->bare[j] | g->bare[t.k]);
                if (pair)
                    pool &= ~common;
                if (retain(&t, 0, pool))
                    return 1;
            }
        }
    return 0;
}

int succeeds69(const uint16_t *L, int n, int s, const uint16_t *A, int test) {
    Graph g;
    setup(&g, L, n, s);
    if ((test & 1) && cheap(&g, g.full, 0, 0, 0, 0, 0))
        return 1;
    if ((test & 2) && choose_leaves(&g, A, (test & 4) != 0))
        return 2;
    return 0;
}

/* Append a vertex of minimum degree. top0, top1 and top2 control the
   total edge count when this degree is 0, 1 or at least 2. */
int children69(const uint16_t *a, int n, int s, int top0, int top1, int top2, uint16_t *out) {
    uint16_t child[MAX];
    int d[MAX], mind = n, e = 0, res = 0;
    for (int i = 0; i < n; i++) {
        d[i] = pop(a[i]);
        mind = mn(mind, d[i]);
        e += d[i];
    }
    e /= 2;
    int before[] = {top0, top1, top2};
    for (int k = 0; k <= mind + 1; k++) {
        if (e + k > before[mn(k, 2)])
            continue;
        unsigned need = 0;
        for (int i = 0; i < n; i++)
            if (d[i] < k)
                need |= BIT(i);
        if (pop(need) > k)
            continue;
        unsigned av = (BIT(n) - 1) ^ need;
        for (unsigned r = av;; r = (r - 1) & av) {
            unsigned m = r | need;
            if (pop(m) == k) {
                bool forbidden = false;
                BITS(i, m) {
                    unsigned h = (i & (i - 1)) & a[id(i)];
                    BITS(j, h) {
                        unsigned y = (j & (j - 1)) & a[id(j)];
                        if (y) {
                            forbidden = true;
                            break;
                        }
                    }
                    if (forbidden)
                        break;
                }
                if (!forbidden) {
                    for (int i = 0; i < n; i++)
                        child[i] = a[i] | (((m >> i) & 1) << n);
                    child[n] = m;
                    if (!succeeds69(child, n + 1, s, NULL, 7))
                        out[res++] = m;
                }
            }
            if (r == 0)
                break;
        }
    }
    return res;
}

/* A K4-free link has at most 81 maximal cliques on twelve vertices,
   even without a degree constraint (Moon and Moser). Each stored edge
   has two endpoints and the link has at most 66 edges. */
#define B64(i) (UINT64_C(1) << (i))
typedef struct {
    unsigned L[MAX], A[MAX], keep[MAX], red[MAX];
    unsigned demands[96];
    int n, m;
    uint8_t u[80], v[80], kind[80], d[80];
    uint64_t nodes, total, limit, *words;
    int edge[MAX][MAX];
    unsigned required, possible;
    unsigned choices[4096];
    int count;
} Model;

/* keep = red or undecided. A legal spoke choice against all completions
   of this partial boundary suffices to discard the whole branch. */
static inline bool universal(const Model *a, unsigned taken, unsigned exclude, int i) {
    while (i < a->m) {
        unsigned x = a->demands[i];
        if (!(x & taken)) {
            bool hit = false;
            BITS(p, x) if (a->red[id(p)] & x) {
                hit = true;
                break;
            }
            if (!hit) {
                BITS(p, x & ~exclude) {
                    int j = id(p);
                    if (universal(a, taken | BIT(j), exclude | a->keep[j], i + 1))
                        return true;
                }
                return false;
            }
        }
        i++;
    }
    return true;
}

/* Enumerate maximal independent sets of the red boundary.
   Keep the inclusion-maximal sets of otherwise unmet demands hit by them. */
static void maximalchoices(Model *a, unsigned taken, unsigned exclude, unsigned open) {
    if (open == 0) {
        if (!taken || (taken | exclude) != (BIT(a->n) - 1))
            return;
        unsigned hit = 0;
        for (int i = 0; i < a->m; i++)
            if (a->demands[i] & taken)
                hit |= BIT(i);
        hit &= a->required;
        int n = a->count;
        for (int i = 0; i < n; i++)
            if (!(hit & ~a->choices[i]))
                return;
        int n2 = 0;
        for (int i = 0; i < n; i++)
            if (a->choices[i] & ~hit)
                a->choices[n2++] = a->choices[i];
        a->choices[n2++] = hit;
        a->count = n2;
        return;
    }
    int u = id(open);
    open ^= BIT(u);
    maximalchoices(a, taken | BIT(u), exclude | a->red[u], open & ~a->red[u]);
    maximalchoices(a, taken, exclude, open);
}
static int any_failure(Model *a, int i, int last) {
    a->nodes++;
    if (universal(a, 0, 0, 0))
        return 0;
    for (;;) {
        if (i == last)
            return 1;
        int u = a->u[i], v = a->v[i];
        // An edge not in a positive face or triangle can simply be red.
        if (!(a->red[u] & a->red[v])) {
            a->red[u] |= BIT(v);
            a->red[v] |= BIT(u);
            int f = any_failure(a, i + 1, last);
            a->red[u] ^= BIT(v);
            a->red[v] ^= BIT(u);
            if (f)
                return 1;
        }
        a->keep[u] ^= BIT(v);
        a->keep[v] ^= BIT(u);
        int f = any_failure(a, i + 1, last);
        a->keep[u] |= BIT(v);
        a->keep[v] |= BIT(u);
        return f;
    }
}

uint64_t adversary(int n, const uint16_t *L, const uint16_t *A) {
    if (n > 12 || n < 1)
        return UINT64_MAX;
    Model a = {0};
    a.n = n;
    int e = 0;
    for (int i = 0; i < n; i++) {
        a.A[i] = a.keep[i] = A[i];
        a.L[i] = L[i];
        if (A[i] & ~L[i])
            return UINT64_MAX;
    }
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            if (A[i] & BIT(j)) {
                if (!(L[i] & L[j]))
                    a.demands[a.m++] = BIT(i) | BIT(j);
                if (!a.A[i] || !a.A[j])
                    return UINT64_MAX;
            }
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            if (A[i] & BIT(j)) {
                for (int k = j + 1; k < n; k++)
                    if (A[i] & A[j] & BIT(k)) {
                        if (L[i] & L[j] & L[k])
                            return UINT64_MAX;
                        a.demands[a.m++] = BIT(i) | BIT(j) | BIT(k);
                    }
                int mode = (A[i] & A[j]) ? 2 : !(L[i] & L[j]);
                if (!mode) {
                    a.red[i] |= BIT(j);
                    a.red[j] |= BIT(i);
                    continue;
                }
                int w = 16 * mode + pop(A[i]) + pop(A[j]);
                int k = e++;
                while (k && a.d[k - 1] > w) {
                    a.d[k] = a.d[k - 1];
                    a.u[k] = a.u[k - 1];
                    a.v[k] = a.v[k - 1];
                    a.kind[k] = a.kind[k - 1];
                    k--;
                }
                a.u[k] = i;
                a.v[k] = j;
                a.kind[k] = mode;
                a.d[k] = w;
            }
    int ok = any_failure(&a, 0, e);
    return 2 * a.nodes + ok;
}

static void fill(Model *a, int i, int last) {

    a->nodes++;
    if (universal(a, 0, 0, 0))
        return;
    if (i == last) {
        a->total++;
        a->required = 0;
        a->count = 0;
        for (int k = 0; k < a->m; k++) {
            unsigned q = a->demands[k];
            bool covered = false;
            BITS(p, q) if (a->red[id(p)] & q) {
                covered = true;
                break;
            }
            if (!covered)
                a->required |= BIT(k);
        }
        a->possible = 0;
        maximalchoices(a, 0, 0, BIT(a->n) - 1);
        for (int j = 0; j < a->count; j++)
            a->possible |= a->required & ~a->choices[j];
        if (a->total <= a->limit) {
            uint64_t mask = 0;
            for (int j = 0; j < a->n; j++)
                BITS(t, a->red[j]) if (id(t) > j) mask |= UINT64_C(1) << a->edge[j][id(t)];
            a->words[a->total - 1] = mask | ((uint64_t)a->possible << 32);
        }
        return;
    }
    int u = a->u[i], v = a->v[i];
    if (!(a->red[u] & a->red[v])) {
        a->red[u] |= BIT(v);
        a->red[v] |= BIT(u);
        fill(a, i + 1, last);
        a->red[u] ^= BIT(v);
        a->red[v] ^= BIT(u);
    }
    a->keep[u] ^= BIT(v);
    a->keep[v] ^= BIT(u);
    fill(a, i + 1, last);
    a->keep[u] |= BIT(v);
    a->keep[v] |= BIT(u);
}
uint64_t failures(int n, const uint16_t *A, int b, const uint16_t *demands, uint64_t limit,
                  uint64_t *out) {
    if (n > 12 || n < 1)
        return UINT64_MAX;
    Model a = {0};
    a.n = n;
    int e = 0;
    for (int i = 0; i < n; i++)
        a.A[i] = a.keep[i] = A[i];
    a.m = b;
    if (b > 30)
        return UINT64_MAX;
    for (int i = 0; i < b; i++)
        a.demands[i] = demands[i];
    a.limit = limit;
    a.words = out;
    const uint16_t *L = A;
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            if (A[i] & BIT(j)) {
                if (e >= 32)
                    return UINT64_MAX;
                a.edge[i][j] = e;
                int mode = (A[i] & A[j]) ? 2 : !(L[i] & L[j]);
                int w = 16 * mode + pop(A[i]) + pop(A[j]);
                int k = e++;
                while (k && a.d[k - 1] > w) {
                    a.d[k] = a.d[k - 1];
                    a.u[k] = a.u[k - 1];
                    a.v[k] = a.v[k - 1];
                    a.kind[k] = a.kind[k - 1];
                    k--;
                }
                a.u[k] = i;
                a.v[k] = j;
                a.kind[k] = mode;
                a.d[k] = w;
            }
    fill(&a, 0, e);
    return a.total;
}

static inline unsigned pack(unsigned x, unsigned mask) {
#ifdef __BMI2__
    return _pext_u32(x, mask);
#else
    unsigned t = 0, k = 1;
    BITS(v, mask) {
        if (v & -v & x)
            t |= k;
        k <<= 1;
    }
    return t;
#endif
}
typedef struct {
    unsigned A[MAX], touched[MAX], red[MAX], demand[32];
    uint64_t X[MAX];
} Row;
static void subsets(Row *r, unsigned open, unsigned taken, unsigned missing) {
    if (!missing)
        return; /* impossible on a failed input */
    BITS(a, r->demand[id(missing)]) {
        int i = id(a);
        if (!(missing & ~r->touched[i]))
            r->X[i] |= B64(pack(taken, r->A[i]));
    }
    BITS(b, open) {
        int j = id(b);
        subsets(r, (b & (b - 1)) & ~r->red[j], taken | BIT(j), missing & ~r->touched[j]);
    }
}
typedef struct {
    uint64_t X, Y;
    unsigned shade;
} Pair;
/* Return one fixed mask X per state and root, followed by one Y and
   the colouring internal to the common pages. The low bit in the page
   order always denotes its smallest original index. */
int groups(int n, const uint16_t *A, int b, const uint16_t *Q, int f, const uint64_t *words,
           uint64_t *out) {
    if (n > 12 || b > 30 || f < 1 || f > (1 << 21))
        return -1;
    Row row = {0};
    unsigned root[MAX] = {0}, onpage[MAX] = {0}, edge[32], in[32] = {0};
    int a[32], d[32], e = 0;
    for (int q = 0; q < b; q++) {
        row.demand[q] = Q[q];
        BITS(t, Q[q]) row.touched[id(t)] |= BIT(q);
    }
    for (int i = 0; i < n; i++) {
        if (__builtin_popcount(A[i]) > 6)
            return -1;
        row.A[i] = A[i];
        for (int j = i + 1; j < n; j++)
            if (A[i] & BIT(j)) {
                if (e >= 26)
                    return -1;
                a[e] = i;
                d[e] = j;
                edge[e] = BIT(i) | BIT(j);
                for (int q = 0; q < b; q++)
                    if ((Q[q] & edge[e]) == edge[e])
                        in[e] |= BIT(q);
                root[i] |= BIT(e);
                root[j] |= BIT(e);
                BITS(v, A[i] & A[j]) onpage[id(v)] |= BIT(e);
                e++;
            }
    }
    for (int t = 0; t < f; t++) {
        unsigned y = (unsigned)words[t], miss = BIT(b) - 1;
        if (y >= BIT(e))
            return -2;
        memset(row.red, 0, sizeof(row.red));
        memset(row.X, 0, sizeof(row.X));
        BITS(p, y) {
            int k = id(p);
            row.red[a[k]] |= BIT(d[k]);
            row.red[d[k]] |= BIT(a[k]);
            miss &= ~in[k];
        }
        if (!miss)
            return -3;
        subsets(&row, BIT(n) - 1, 0, miss);
        for (int i = 0; i < n; i++)
            out[(i * f + t) * 3] = row.X[i];
    }
    int cap = 1;
    while (cap < 4 * f)
        cap *= 2;
    unsigned *old = (unsigned *)malloc(cap * sizeof(unsigned));
    Pair *rows = malloc(cap * sizeof(Pair));
    if (!old || !rows) {
        free(old);
        free(rows);
        return -4;
    }
    int result = 0;
    for (int i = 0; i < n; i++) {
        memset(old, 0xff, cap * sizeof(unsigned));
        for (int t = 0; t < f; t++) {
            unsigned y = (unsigned)words[t], key = y & ~root[i];
            unsigned pos = ((key * 2654435761u) ^ (key * 2654435761u >> 13)) & (cap - 1);
            while (old[pos] != UINT32_MAX && old[pos] != key)
                pos = (pos + 1) & (cap - 1);
            uint64_t X = out[(i * f + t) * 3];
            if (old[pos] == UINT32_MAX) {
                old[pos] = key;
                rows[pos] = (Pair){X, 0, pack(y, onpage[i])};
                result++;
            } else if (rows[pos].X != X) {
                free(old);
                free(rows);
                return -5;
            }
            rows[pos].Y |= B64(pack(y, root[i]));
            out[(i * f + t) * 3 + 1] = pos;
        }
        for (int t = 0; t < f; t++) {
            uint64_t *p = out + (i * f + t) * 3;
            Pair x = rows[p[1]];
            p[1] = x.Y;
            p[2] = x.shade;
            if (x.X && (x.Y & 1)) {
                free(old);
                free(rows);
                return -6;
            }
        }
    }
    free(old);
    free(rows);
    return result;
}

/* For each failed boundary keep the inclusion-minimal nonempty
   demand sets missed by a choice of spokes. */
typedef struct {
    unsigned possible, n;
    unsigned *miss;
} Conflicts;
static int rows(Model *a, int n, int f, const uint64_t *words, Conflicts *out) {
    unsigned edge[MAX][MAX] = {{0}};
    int e = 0;
    for (int i = 0; i < n; i++)
        for (int j = i + 1; j < n; j++)
            if (a->A[i] & BIT(j))
                edge[i][j] = e++;
    if (e > 31)
        return 0;
    for (int j = 0; j < f; j++) {
        unsigned y = (unsigned)words[j];
        memset(a->red, 0, sizeof(a->red));
        for (int u = 0; u < n; u++)
            for (int v = u + 1; v < n; v++)
                if ((a->A[u] & BIT(v)) && (y & BIT(edge[u][v]))) {
                    a->red[u] |= BIT(v);
                    a->red[v] |= BIT(u);
                }
        a->required = 0;
        a->count = 0;
        for (int k = 0; k < a->m; k++) {
            unsigned q = a->demands[k];
            bool covered = false;
            BITS(p, q) if (a->red[id(p)] & q) {
                covered = true;
                break;
            }
            if (!covered)
                a->required |= BIT(k);
        }
        maximalchoices(a, 0, 0, BIT(n) - 1);
        unsigned len = out[j].n = a->count;
        if (!len)
            return 0;
        out[j].possible = words[j] >> 32;
        out[j].miss = malloc(len * sizeof(unsigned));
        if (!out[j].miss)
            return 0;
        for (unsigned t = 0; t < len; t++) {
            out[j].miss[t] = a->required & ~a->choices[t];
            if (!out[j].miss[t])
                return 0;
        }
    }
    return 1;
}
uint64_t cases(int n, const uint16_t *A, int b, const uint16_t *Q, int f, const uint64_t *words,
               uint64_t limit, uint64_t *out) {
    if (n > 12 || b > 22 || f < 1 || f > (1 << 21))
        return UINT64_MAX;
    Model a = {0};
    a.n = n;
    a.m = b;
    unsigned used[MAX] = {0};
    for (int i = 0; i < n; i++)
        a.A[i] = A[i];
    for (int i = 0; i < b; i++) {
        a.demands[i] = Q[i];
        BITS(t, Q[i]) used[id(t)] |= BIT(i);
    }
    Conflicts *vals = calloc(f, sizeof(Conflicts));
    if (!vals || !rows(&a, n, f, words, vals))
        return UINT64_MAX;
    uint64_t count = 0;
    for (unsigned B = 1; B < BIT(b); B++) {
        int i = 0;
        while (i < n && (used[i] & B))
            i++;
        if (i < n)
            continue;
        unsigned full = 0;
        uint64_t first = count++;
        for (int j = 0; j < f; j++) {
            unsigned can = 0;
            Conflicts v = vals[j];
            unsigned k = 0;
            for (; k < v.n; k++) {
                unsigned g = v.miss[k] & B;
                if (!g)
                    break;
                if (!(g & (g - 1)))
                    can |= g;
            }
            if (k != v.n)
                continue;
            can &= v.possible;
            full |= can;
            if (count < limit)
                out[count] = ((uint64_t)can << 32) | j;
            count++;
        }
        if (full != B) {
            count = first;
            continue;
        }
        if (first < limit)
            out[first] = ((count - first - 1) << 32) | B;
    }
    for (int j = 0; j < f; j++)
        free(vals[j].miss);
    free(vals);
    return count;
}
