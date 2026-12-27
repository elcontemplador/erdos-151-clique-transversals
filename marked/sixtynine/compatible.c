/* Inclusion checker for the two-centre test. */
#include <stdint.h>
#include <stddef.h>

typedef uint32_t ui;
typedef struct {
    ui s[4], m[4], h[4], t[4];
    const ui *left, *right, *pool;
    const ui *fam[4];
    ui prev[4], goal[4];
} test;

/* Slot j is a row change, represented by packed XOR (left,right) with original.
   Membership of a blocked rectangle is checked for an initial segment before
   another slot is added. Every row family being tested contains the starting point. */
static int ok(const test *a, int i, ui x, ui y) {
    if (i < 0)
        return (a->right[y] & ~a->left[x]) == 0;
    const ui *z = a->pool + a->prev[i];
    int n = (int)*z++;
    for (int j = 0; j < n; ++j) {
        ui b = *z++;
        if (!ok(a, i - 1, x ^ (b >> 16), y ^ (b & 65535)))
            return 0;
    }
    return 1;
}

static int choose(test *a, int i, int count, ui u, ui v) {
    if (i >= count)
        return 1;
    const ui *f = a->fam[i];
    int n = (int)*f++;
    for (int k = 0; k < n; ++k) {
        const ui *z = a->pool + (a->prev[i] = *f++);
        int r = (int)*z++;
        int pass = 1;
        for (int j = 0; j < r; ++j) {
            ui q = *z++;
            if (q && !ok(a, i - 1, u ^ (q >> 16), v ^ (q & 65535))) {
                pass = 0;
                break;
            }
        }
        if (pass && choose(a, i + 1, count, u, v))
            return 1;
    }
    return 0;
}

/* Given a list of profile tuples, return a bit mask of witnessed ones. One bit per tuple.
   0 means no restrictions beyond the initial live, blocked record.
   A nonzero parameter gives the table of acceptable row families for each current point. */
#ifdef _WIN32
__declspec(dllexport)
#endif
ui compatible(ui k, ui n, ui m, const ui *spans, const ui *liveleft, const ui *crossleft,
              const ui *right, const ui *library, ui profiles, const ui *tasks, ui request) {
    test a;
    a.left = crossleft;
    a.right = right;
    a.pool = library;
    for (ui j = 0; j < k; ++j) {
        ui p = spans[4 * j], q = spans[4 * j + 1], b = spans[4 * j + 2], c = spans[4 * j + 3];
        a.s[j] = p;
        a.m[j] = (1u << q) - 1;
        a.h[j] = b;
        a.t[j] = q;
        a.goal[j] = (1u << c) - 1;
    }
    ui done = 0;
    for (ui u = 0; u < n; ++u) {
        if (!liveleft[u] || !crossleft[u])
            continue;
        for (ui v = 0; v < m; ++v) {
            if (!right[v] || (right[v] & ~crossleft[u]))
                continue;
            ui digits[4];
            for (ui j = 0; j < k; ++j)
                digits[j] = ((u >> a.s[j]) & a.m[j]) | (((v >> a.h[j]) & a.goal[j]) << a.t[j]);
            for (ui r = 0; r < profiles; ++r) {
                if (!((request & ~done) >> r & 1))
                    continue;
                int count = 0;
                for (ui j = 0; j < k; ++j) {
                    ui p = tasks[k * r + j];
                    if (!p)
                        continue;
                    const ui *f = library + library[p + digits[j]];
                    if (!*f) {
                        count = -1;
                        break;
                    }
                    int y = count++;
                    while (y > 0 && a.fam[y - 1][0] > f[0]) {
                        a.fam[y] = a.fam[y - 1];
                        --y;
                    }
                    a.fam[y] = f;
                }
                if (count >= 0 && choose(&a, 0, count, u, v)) {
                    done |= 1u << r;
                    if (done == request)
                        return done;
                }
            }
        }
    }
    return done;
}
