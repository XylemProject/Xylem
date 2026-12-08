// bench2 harness: JavaScript on node (Tier N, two u32 halves). Protocol and policy: xylem/bench2/driver.py.
// node bench2_harness.js <port.js | @identity | @light | @heavy> <function> <arity>
// The timed loop is generated once per (arity, scalar|multi) so the call site is a direct fn(d[at], ...) over a flat
// Float64Array: a spread call (fn(...args)) costs ~10 ns in V8 and would bury the function under harness overhead.
"use strict";
const fs = require("fs");
const path = require("path");

function xylem_bench_identity(x) { return x; }
function xylem_bench_light(x) { return x + 1.0; }
function xylem_bench_heavy(x) { for (let k = 0; k < 64; k++) x = x * 1.0000001 + 0.5; return x; }
const FIX = { identity: xylem_bench_identity, light: xylem_bench_light, heavy: xylem_bench_heavy };

const [sel, name, arityS] = process.argv.slice(2);
const ARITY = Number(arityS);
let fn;
if (sel.startsWith("@")) {
  fn = FIX[sel.slice(1)];
} else {
  const mod = require(path.resolve(sel));
  fn = mod && typeof mod[name] === "function" ? mod[name] : undefined;
  if (!fn) {  // port without module.exports: evaluate it and pick the function by name
    const src = fs.readFileSync(sel, "utf8");
    fn = new Function("module", "exports", "require", src + "\nreturn " + name + ";")({ exports: {} }, {}, require);
  }
}
if (typeof fn !== "function") throw new Error("function not found: " + name);

const xyF64 = new Float64Array(1), xyU32 = new Uint32Array(xyF64.buffer);
globalThis.__xyCk = null;
globalThis.__xyD = new Float64Array(0);
globalThis.__xyN = 0;

function makeBench2(arity, multi) {
  const args = Array.from({ length: arity }, (_, k) => `d[at + ${k}]`).join(", ");
  // Halves summed as plain float64, exact while below 2^53; reduced mod 2^32 only when a sum passes 4e15 (one
  // predictable compare per pass; n < 1e6 cases keeps every partial sum < 2^53). An int32-style
  // `(lo + U[0]) >>> 0` fold made V8 deoptimise to a slower tier mid-measurement (smoke 2026-12-08), and a `%`
  // every pass costs an fmod call.
  const fold = (v) => `F[0] = +(${v}); lo += U[0]; hi += U[1];`;
  const inner = multi ? `const r = fn(${args}); for (let k = 0; k < r.length; k++) { ${fold("r[k]")} }`
                      : fold(`fn(${args})`);
  const src = `return function bench2(loops) {
    let lo = 0.0, hi = 0.0;
    const t0 = hr();
    for (let l = 0; l < loops; l++) {
      const d = G.__xyD, n = G.__xyN;   // opaque per pass: global property loads the JIT must re-check
      for (let c = 0, at = 0; c < n; c++, at += ${arity}) { ${inner} }
      if (hi > 4.0e15 || lo > 4.0e15) { lo %= 4294967296.0; hi %= 4294967296.0; }
    }
    lo %= 4294967296.0; hi %= 4294967296.0;
    const ns = hr() - t0;
    G.__xyCk = [lo, hi];
    return [ns, lo, hi];
  };`;
  return new Function("fn", "F", "U", "G", "hr", src)(fn, xyF64, xyU32, globalThis, process.hrtime.bigint);
}

const out = (s) => fs.writeSync(1, s);
let buf = "", pending = 0, rows = [], bench = null;

function argsOf(c) { return Array.from(globalThis.__xyD.subarray(c * ARITY, (c + 1) * ARITY)); }

function handle(line) {
  const f = line.trim().split(/\s+/);
  if (!f[0]) return;
  try {
    if (pending > 0) {
      rows.push(...f.map(Number));
      if (--pending === 0) {
        globalThis.__xyD = Float64Array.from(rows);
        const r0 = globalThis.__xyN ? fn(...argsOf(0)) : 0;
        bench = makeBench2(ARITY, Array.isArray(r0));
        out("ok\n");
      }
      return;
    }
    if (f[0] === "quit") process.exit(0);
    if (f[0] === "cases") {
      rows = [];
      globalThis.__xyN = pending = Number(f[1]);
      if (Number(f[2]) !== ARITY) throw new Error("arity mismatch");
      if (pending === 0) { bench = makeBench2(ARITY, false); out("ok\n"); }
    } else if (f[0] === "call") {
      const r = fn(...argsOf(Number(f[1])));
      const vals = Array.isArray(r) ? r : [r];
      out("ok " + vals.length + " " + vals.map((v) => String(+v)).join(" ") + "\n");
    } else if (f[0] === "bench2") {
      const [ns, lo, hi] = bench(Number(f[1]));
      out("ok " + ns + " " + ((BigInt(hi) << 32n) | BigInt(lo)) + "\n");
    } else out("err unknown request\n");
  } catch (e) {
    out("err " + String(e && e.message || e).replace(/\n/g, " ") + "\n");
  }
}

process.stdin.on("data", (chunk) => {
  buf += chunk.toString("utf8");
  let i;
  while ((i = buf.indexOf("\n")) >= 0) {
    const line = buf.slice(0, i);
    buf = buf.slice(i + 1);
    handle(line);
  }
});
process.stdin.on("end", () => process.exit(0));
