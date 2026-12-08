// xylem:job xylem:math.normalize_2d
// xylem:function normalize_2d_ts

export function normalize_2d_ts(x: number, y: number): [number, number] {
  const length = Math.sqrt(x * x + y * y);
  if (length === 0) {
    return [0.0, 0.0];
  }
  return [x / length, y / length];
}
