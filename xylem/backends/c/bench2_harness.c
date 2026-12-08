/* bench2 harness: C (Tier N, u64 bit sum) [asm-clobber+u64sum]. Protocol and policy: xylem/bench2/driver.py.
 *
 * Built as a DLL by xylem/bench2/langs.py from a generated glue TU:
 *     #define XY_ARITY n / #define XY_NOUT w / #include "<port>.c" / #include "bench2_harness.c"
 *     static inline void xy_call(const double *a, double *o) { o[0] = fn(a[0], ...); }
 * so the port call is direct and may inline, as in v1's native_bench. xylem/bench2/native_host.py drives the exports.
 */
#include <stdint.h>
#include <string.h>

#ifndef XY_ARITY
#error "define XY_ARITY before including bench2_harness.c"
#endif
#ifndef XY_NOUT
#error "define XY_NOUT before including bench2_harness.c"
#endif

#ifdef __cplusplus
#define XY_EXTERN extern "C"
#else
#define XY_EXTERN
#endif

#if defined(_WIN32)
#define XY_EXPORT XY_EXTERN __declspec(dllexport)
#  if defined(_WINDOWS_)
#    define XY_QPC(p) QueryPerformanceCounter((LARGE_INTEGER *)(p))
#    define XY_QPF(p) QueryPerformanceFrequency((LARGE_INTEGER *)(p))
#  else
XY_EXTERN __declspec(dllimport) int __stdcall QueryPerformanceCounter(long long *);
XY_EXTERN __declspec(dllimport) int __stdcall QueryPerformanceFrequency(long long *);
#    define XY_QPC(p) QueryPerformanceCounter(p)
#    define XY_QPF(p) QueryPerformanceFrequency(p)
#  endif
static long long xy_now_ns(void) {
    long long count = 0, freq = 1;
    XY_QPC(&count);
    XY_QPF(&freq);
    return (count / freq) * 1000000000LL + (count % freq) * 1000000000LL / freq;
}
#else
#include <time.h>
#define XY_EXPORT XY_EXTERN __attribute__((visibility("default")))
static long long xy_now_ns(void) {
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return (long long)ts.tv_sec * 1000000000LL + ts.tv_nsec;
}
#endif

/* bench fixtures (v2 §5): floor, lower canary, upper canary */
static double xylem_bench_identity(double x) { return x; }
static double xylem_bench_light(double x) { return x + 1.0; }
static double xylem_bench_heavy(double x) {
    for (int k = 0; k < 64; ++k) x = x * 1.0000001 + 0.5;
    return x;
}

static inline void xy_call(const double *a, double *o); /* defined by the glue, after this file */

static inline uint64_t xy_bits(double r) { uint64_t u; memcpy(&u, &r, 8); return u; }
static volatile uint64_t xy_sink_ck;

XY_EXPORT void xylem_bench2_shape(int *arity, int *nout) { *arity = XY_ARITY; *nout = XY_NOUT; }

XY_EXPORT void xylem_bench2_call(const double *a, double *o) { xy_call(a, o); }

XY_EXPORT long long xylem_bench2(const double *xy_d, int xy_n, int xy_loops, uint64_t *xy_ck) {
    uint64_t acc = 0;
    double o[XY_NOUT];
    long long t0 = xy_now_ns();
    for (int l = 0; l < xy_loops; ++l) {
        __asm__ __volatile__("" : "+r"(xy_d) : : "memory");           /* opaque args per pass */
        for (int c = 0; c < xy_n; ++c) {
            xy_call(xy_d + (long)c * XY_ARITY, o);
            for (int k = 0; k < XY_NOUT; ++k) {
                double r = o[k];
                __asm__ __volatile__("" : : "r,m"(r) : "memory");     /* v1 escape */
                acc += xy_bits(r);                                     /* unsigned: wraps */
            }
        }
    }
    long long t1 = xy_now_ns();
    xy_sink_ck = acc;                                                  /* once per batch */
    *xy_ck = acc;
    (void)xylem_bench_identity; (void)xylem_bench_light; (void)xylem_bench_heavy;
    return t1 - t0;
}
