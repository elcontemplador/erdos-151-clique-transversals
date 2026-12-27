// Cover all core hosts on ten marked vertices that realize a possible
// failure on eight endpoints or at a pair of adjacent ordinary centres.
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
#include <utility>
#include <array>
#include <map>
#include <cassert>
#include <chrono>
#if defined(__BMI2__)
#include <immintrin.h>
#endif
using U = uint64_t;
using namespace std;
static double now() {
    return chrono::duration<double>(chrono::steady_clock::now().time_since_epoch()).count();
}
static int count(U x) { return __builtin_popcountll(x); }
static int idx(U x) { return __builtin_ctzll(x); }
static U bit(int x) { return U(1) << x; }
static U deposit(U bits, U mask) {
#if defined(__BMI2__)
    return _pdep_u64(bits, mask);
#else
    U a = 0;
    for (; mask; mask &= mask - 1, bits >>= 1)
        if (bits & 1)
            a |= mask & -mask;
    return a;
#endif
}
static U extract(U bits, U mask) {
#if defined(__BMI2__)
    return _pext_u64(bits, mask);
#else
    U a = 0, b = 1;
    for (; mask; mask &= mask - 1, b <<= 1)
        if ((mask & -mask) & bits)
            a |= b;
    return a;
#endif
}
static U all = bit(45) - 1;
static U mark, E[10][10], maskQ[1024];
static int A[45], B[45];
struct Event {
    U g, r;
};
struct Group {
    U domain;
    vector<Event> events;
    vector<U> roots;
};
static U read1(FILE *f) {
    U x;
    if (fread(&x, 8, 1, f) != 1)
        abort();
    return x;
}
static vector<Group> data0;
static void load(const char *fname) {
    int q = 0;
    for (int i = 0; i < 10; i++)
        for (int j = i + 1; j < 10; j++) {
            A[q] = i;
            B[q] = j;
            E[i][j] = E[j][i] = bit(q++);
        }
    for (int i = 0; i < 1024; i++) {
        U g = 0;
        for (int j = 0; j < 45; j++)
            if ((i >> A[j] & 1) && (i >> B[j] & 1))
                g |= bit(j);
        maskQ[i] = g;
    }
    FILE *f = fopen(fname, "rb");
    if (!f)
        abort();
    mark = read1(f);
    int total = read1(f);
    for (int i = 0; i < total; i++) {
        U h = read1(f);
        int n = read1(f), m = read1(f);
        Group t{h, {}, {}};
        for (int j = 0; j < n; j++) {
            U w = read1(f), r = read1(f);
            if ((w & ~h) || (r & ~w) || (mark & h & ~r))
                abort();
            t.events.push_back({w, r});
        }
        for (int j = 0; j < m; j++)
            t.roots.push_back(read1(f));
        data0.push_back(std::move(t));
    }
    if (fgetc(f) != EOF)
        abort();
    fclose(f);
}
struct Index {
    U dom, inter, var;
    vector<pair<U, int>> order;
    Index(const Group &g, U free)
        : dom(g.domain), inter(dom & ~free), var(extract(free & ~dom, free)) {
        order.reserve(g.events.size());
        for (int i = 0; i < int(g.events.size()); i++)
            order.push_back({g.events[i].g & inter, i});
        sort(order.begin(), order.end());
    }
};
struct Active {
    Event e;
    int next;
};
static U nodes = 0, full = 0, k5 = 0, failures = 0, entries = 0, badred = 0;
static int nb[10];
static U demands[500];
static int demand_count;
static vector<Active> bad;
static int start;
// Add one edge of the first missed maximal clique. If none is missed
// and a forbidden red pattern is matched, a strictly larger solution
// must make at least one of its blue edges red.
static bool search(U red, int pos) {
    nodes++;
    U goal = 0;
    for (; pos < demand_count; pos++)
        if (!(red & demands[pos])) {
            goal = demands[pos];
            break;
        }
    if (!goal) {
        for (int i = start; i >= 0; i = bad[i].next) {
            Event e = bad[i].e;
            if ((red & e.g) == e.r) {
                badred++;
                goal = e.g & ~red;
                if (!goal)
                    return false;
                break;
            }
        }
        if (!goal)
            return true;
    }
    for (U q = goal; q; q &= q - 1) {
        int j = idx(q), a = A[j], b = B[j];
        if (nb[a] & nb[b])
            continue;
        nb[a] |= 1 << b;
        nb[b] |= 1 << a;
        bool got = search(red | bit(j), pos);
        nb[a] ^= 1 << b;
        nb[b] ^= 1 << a;
        if (got)
            return true;
    }
    return false;
}
struct Demand {
    U e;
    int n;
    U extra[10];
};
static bool root(U base, U free, const vector<Index> &I) {
    const U top = base | free;
    int L = 1 << count(free);
    vector<int> heads(L, -1);
    bad.clear();
    // Each event on a second domain constrains some of the free bits.
    // Group them by exact agreement on the already fixed positions.
    // Assign each compatible event to all its completions.
    for (int j = 0; j < int(I.size()); j++) {
        const Index &tab = I[j];
        U key = base & tab.inter;
        auto it = lower_bound(tab.order.begin(), tab.order.end(), make_pair(key, 0));
        for (; it != tab.order.end() && it->first == key; it++) {
            Event e = data0[j].events[it->second];
            U off = extract(e.g, free);
            for (U w = tab.var;; w = (w - 1) & tab.var) {
                int x = int(off | w);
                bad.push_back({e, heads[x]});
                heads[x] = int(bad.size()) - 1;
                if (!w)
                    break;
            }
        }
    }
    entries += bad.size();
    vector<U> forbid;
    vector<Demand> tests;
    for (int s = 2; s <= 5; s++)
        for (int j = 0; j < 1024; j++) {
            U h = maskQ[j];
            if (count(j) != s || (h & ~top))
                continue;
            if (s == 5) {
                forbid.push_back(h);
                continue;
            }
            if (h & mark)
                continue;
            Demand d{h, 0, {}};
            bool covered = false;
            for (int t = 0; t < 10; t++)
                if (!(j >> t & 1)) {
                    U w = maskQ[j | (1 << t)] ^ h;
                    if (!(w & ~base))
                        covered = true;
                    if (!(w & ~top))
                        d.extra[d.n++] = w;
                }
            if (!covered)
                tests.push_back(d);
        }
    for (int j = 0; j < L; j++) {
        U g = base | deposit(j, free);
        start = heads[j];
        if (start < 0)
            abort();
        full++;
        bool skip = false;
        for (U h : forbid)
            if (!(h & ~g)) {
                skip = true;
                break;
            }
        if (skip) {
            k5++;
            continue;
        }
        demand_count = 0;
        for (const Demand &d : tests)
            if (!(d.e & ~g)) {
                bool ok = true;
                for (int i = 0; i < d.n; i++)
                    if (!(d.extra[i] & ~g)) {
                        ok = false;
                        break;
                    }
                if (ok)
                    demands[demand_count++] = d.e;
            }
        if (demand_count > 375)
            abort();
        if (!search(mark, 0)) {
            failures++;
            printf("left %llu %d %d\n", (unsigned long long)g, demand_count, j);
            fflush(stdout);
            if (failures >= 3)
                return false;
        }
    }
    return true;
}
int main(int argc, char **argv) {
    if (argc < 2)
        return 1;
    load(argv[1]);
    double t = now();
    for (U q = mark; q; q &= q - 1) {
        int j = idx(q), a = A[j], b = B[j];
        if (nb[a] & nb[b])
            abort();
        nb[a] |= 1 << b;
        nb[b] |= 1 << a;
    }
    if (argc != 5)
        return 1;
    int handled = 0;
    for (const Group &g : data0) {
        if (g.roots.empty())
            continue;
        U free = all & ~(mark | g.domain);
        if (count(free) > 17)
            abort();
        vector<Index> I;
        for (const Group &other : data0)
            I.emplace_back(other, free);
        for (U r : g.roots) {
            if (!root(mark | r, free, I))
                return 2;
            handled++;
        }
    }
    printf("done %d full %llu K5 %llu nodes %llu entries %llu avoids %llu fails %llu %.3f\n",
           handled, (unsigned long long)full, (unsigned long long)k5, (unsigned long long)nodes,
           (unsigned long long)entries, (unsigned long long)badred, (unsigned long long)failures,
           now() - t);
    if (failures || handled != atoi(argv[2]) || full != strtoull(argv[3], nullptr, 10) ||
        k5 != strtoull(argv[4], nullptr, 10))
        return 2;
    return 0;
}
