// xylem:job xylem:math.median3
// xylem:function median3_ts

export function median3_ts(x: number, y: number, z: number): number {
  if (x > y) [x, y] = [y, x];
  if (y > z) [y, z] = [z, y];
  if (x > y) [x, y] = [y, x];
  return y;
}
