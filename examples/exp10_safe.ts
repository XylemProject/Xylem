// xylem:job xylem:math.exp10_safe
// xylem:function exp10_safe_ts

export function exp10_safe_ts(x: number): number | null {
  if (!(Number.isFinite(x))) return null;
  // math.pow raises OverflowError on overflow; the Python port returns None.
  const r = Math.pow(10.0, x);
  if (!Number.isFinite(r)) return null;
  return r;
}
