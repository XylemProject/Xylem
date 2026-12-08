// xylem:job xylem:math.min3
// xylem:function min3_ts

export function min3_ts(x: number, y: number, z: number): number {
  const m = x <= y ? x : y;
  return m <= z ? m : z;
}
