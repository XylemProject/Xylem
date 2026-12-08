// xylem:job xylem:math.exp2_safe
// xylem:function exp2_safe_ts

export function exp2_safe_ts(x: number): number | null {
  if (!(Number.isFinite(x))) return null;
  // math.pow raises OverflowError on overflow; the Python port returns None.
  const r = Math.pow(2.0, x);
  if (!Number.isFinite(r)) return null;
  return r;
}
