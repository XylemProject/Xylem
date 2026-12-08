// bench2 harness: Rust (Tier N, u64 bit sum) [black_box+u64sum]. Protocol and policy: xylem/bench2/driver.py.
//
// xylem/bench2/langs.py concatenates <port>.rs + this file + a generated glue into one cdylib crate:
//     const XY_ARITY: usize = n; const XY_NOUT: usize = w;
//     #[inline] fn xy_call(a: &[f64], o: &mut [f64]) { o[0] = fn(a[0], ...); }
// Full paths only (no `use`), so nothing here can clash with the port's own imports.

#[allow(dead_code)]
fn xylem_bench_identity(x: f64) -> f64 { x }
#[allow(dead_code)]
fn xylem_bench_light(x: f64) -> f64 { x + 1.0 }
#[allow(dead_code)]
fn xylem_bench_heavy(mut x: f64) -> f64 {
    for _ in 0..64 { x = x * 1.0000001 + 0.5; }
    x
}

static XY_SINK_CK: std::sync::atomic::AtomicU64 = std::sync::atomic::AtomicU64::new(0);

#[no_mangle]
pub extern "C" fn xylem_bench2_shape(arity: *mut i32, nout: *mut i32) {
    unsafe { *arity = XY_ARITY as i32; *nout = XY_NOUT as i32; }
}

#[no_mangle]
pub extern "C" fn xylem_bench2_call(a: *const f64, o: *mut f64) {
    let (a, o) = unsafe { (std::slice::from_raw_parts(a, XY_ARITY), std::slice::from_raw_parts_mut(o, XY_NOUT)) };
    xy_call(a, o);
}

#[no_mangle]
pub extern "C" fn xylem_bench2(d: *const f64, n: i32, loops: i32, ck: *mut u64) -> i64 {
    let n = n as usize;
    let mut acc: u64 = 0;
    let mut o = [0.0f64; XY_NOUT];
    let t0 = std::time::Instant::now();
    for _ in 0..loops {
        let d = std::hint::black_box(d);                        // opaque args per pass
        let all = unsafe { std::slice::from_raw_parts(d, n * XY_ARITY) };
        for c in 0..n {
            xy_call(&all[c * XY_ARITY..(c + 1) * XY_ARITY], &mut o);
            for k in 0..XY_NOUT {
                let r = std::hint::black_box(o[k]);
                acc = acc.wrapping_add(r.to_bits());
            }
        }
    }
    let el = t0.elapsed().as_nanos() as i64;
    XY_SINK_CK.store(acc, std::sync::atomic::Ordering::Relaxed);   // once per batch
    unsafe { *ck = acc; }
    el
}
