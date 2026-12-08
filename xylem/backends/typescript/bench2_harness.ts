// bench2 harness: TypeScript on Deno (Tier N, two u32 halves). Protocol and policy: xylem/bench2/driver.py.
// deno run --allow-read bench2_harness.ts <port.ts | @identity | @light | @heavy> <function> <arity>
// Deno is a different V8 build from node: JS-vs-TS compares runtimes, not languages (v2 §6).
// The timed loop is generated once per (arity, scalar|multi) so the call site is a direct fn(d[at], ...) over a flat
// Float64Array (a spread call costs ~10 ns in V8).

export function xylem_bench_identity(x: number): number { return x; }
export function xylem_bench_light(x: number): number { return x + 1.0; }
export function xylem_bench_heavy(x: number): number {
  for (let k = 0; k < 64; k++) x = x * 1.0000001 + 0.5;
  return x;
}
const FIX: Record<string, (x: number) => number> = {
  identity: xylem_bench_identity, light: xylem_bench_light, heavy: xylem_bench_heavy,
};

type Fn = (...a: number[]) => number | number[];
type Bench = (loops: number) => [number, number, number];
// Clock: performance.now() (as v1's ts_caller), in ns. Deno gives sub-microsecond resolution; runs are ~200 ms.
const xyNowNs = (): number => performance.now() * 1e6;
const [sel, name, arityS] = Deno.args;
const ARITY = Number(arityS);
let fn: Fn;
if (sel.startsWith("@")) {
  fn = FIX[sel.slice(1)] as Fn;
} else {
  let p = sel.replaceAll("\\", "/");
  if (!p.startsWith("/")) p = "/" + p;
  const mod = await import("file://" + p);
  fn = (mod[name] ?? mod.default) as Fn;
}
if (typeof fn !== "function") throw new Error("function not found: " + name);

const xyF64 = new Float64Array(1), xyU32 = new Uint32Array(xyF64.buffer);
const G = globalThis as unknown as { __xyD: Float64Array; __xyN: number; __xyCk: number[] | null };
G.__xyCk = null;
G.__xyD = new Float64Array(0);
G.__xyN = 0;

function makeBench2(arity: number, multi: boolean): Bench {
  const args = Array.from({ length: arity }, (_, k) => `d[at + ${k}]`).join(", ");
  // Halves summed as plain float64, exact while below 2^53; reduced mod 2^32 only when a sum passes 4e15 (one
  // predictable compare per pass; n < 1e6 cases keeps every partial sum < 2^53). An int32-style
  // `(lo + U[0]) >>> 0` fold made V8 deoptimise to a slower tier mid-measurement (smoke 2026-12-08), and a `%`
  // every pass costs an fmod call.
  const fold = (v: string) => `F[0] = +(${v}); lo += U[0]; hi += U[1];`;
  const inner = multi ? `const r = fn(${args}); for (let k = 0; k < r.length; k++) { ${fold("r[k]")} }`
                      : fold(`fn(${args})`);
  const src = `return function bench2(loops) {
    let lo = 0.0, hi = 0.0;
    const t0 = hr();
    for (let l = 0; l < loops; l++) {
      const d = G.__xyD, n = G.__xyN;   // opaque per pass
      for (let c = 0, at = 0; c < n; c++, at += ${arity}) { ${inner} }
      if (hi > 4.0e15 || lo > 4.0e15) { lo %= 4294967296.0; hi %= 4294967296.0; }
    }
    lo %= 4294967296.0; hi %= 4294967296.0;
    const ns = hr() - t0;
    G.__xyCk = [lo, hi];
    return [ns, lo, hi];
  };`;
  return new Function("fn", "F", "U", "G", "hr", src)(fn, xyF64, xyU32, G, xyNowNs) as Bench;
}

const enc = new TextEncoder();
function out(s: string): void {
  const data = enc.encode(s);
  let off = 0;
  while (off < data.length) off += Deno.stdout.writeSync(data.subarray(off));
}

let pending = 0;
let rows: number[] = [];
let bench: Bench | null = null;
const argsOf = (c: number) => Array.from(G.__xyD.subarray(c * ARITY, (c + 1) * ARITY));

function handle(line: string): void {
  const f = line.trim().split(/\s+/);
  if (!f[0]) return;
  try {
    if (pending > 0) {
      rows.push(...f.map(Number));
      if (--pending === 0) {
        G.__xyD = Float64Array.from(rows);
        const r0 = G.__xyN ? fn(...argsOf(0)) : 0;
        bench = makeBench2(ARITY, Array.isArray(r0));
        out("ok\n");
      }
      return;
    }
    if (f[0] === "quit") Deno.exit(0);
    if (f[0] === "cases") {
      rows = [];
      G.__xyN = pending = Number(f[1]);
      if (Number(f[2]) !== ARITY) throw new Error("arity mismatch");
      if (pending === 0) { bench = makeBench2(ARITY, false); out("ok\n"); }
    } else if (f[0] === "call") {
      const r = fn(...argsOf(Number(f[1])));
      const vals = Array.isArray(r) ? r : [r];
      out("ok " + vals.length + " " + vals.map((v) => String(+v)).join(" ") + "\n");
    } else if (f[0] === "bench2") {
      const [ns, lo, hi] = bench!(Number(f[1]));
      out("ok " + Math.round(ns) + " " + ((BigInt(hi) << 32n) | BigInt(lo)) + "\n");
    } else out("err unknown request\n");
  } catch (e) {
    out("err " + String((e as Error)?.message ?? e).replace(/\n/g, " ") + "\n");
  }
}

const dec = new TextDecoder();
let buf = "";
for await (const chunk of Deno.stdin.readable) {
  buf += dec.decode(chunk, { stream: true });
  let i;
  while ((i = buf.indexOf("\n")) >= 0) {
    const line = buf.slice(0, i);
    buf = buf.slice(i + 1);
    handle(line);
  }
}
