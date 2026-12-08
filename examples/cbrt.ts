// xylem:job xylem:math.cbrt
// xylem:function cbrt_ts

function _copysign(x: number, y: number): number {
  const ax = Math.abs(x);
  return (y < 0 || Object.is(y, -0)) ? -ax : ax;
}

export function cbrt_ts(x: number): number {
  return _copysign(Math.abs(x) ** (1 / 3), x);
}
