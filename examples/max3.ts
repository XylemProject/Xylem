// xylem:job xylem:math.max3
// xylem:function max3_ts

export function max3_ts(x: number, y: number, z: number): number {
  const m = x >= y ? x : y;
  return m >= z ? m : z;
}
