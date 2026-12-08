// xylem:job xylem:math.cbrt_safe
// xylem:function cbrt_safe_ts

function _copysign(x: number, y: number): number {
  const ax = Math.abs(x);
  return (y < 0 || Object.is(y, -0)) ? -ax : ax;
}

export function cbrt_safe_ts(x: number): number | null {
  if (!(Number.isFinite(x))) return null;
  return _copysign(Math.abs(x) ** (1 / 3), x);
}
