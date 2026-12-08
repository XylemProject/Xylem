// xylem:job xylem:math.normalize_3d
// xylem:function normalize_3d_ts

export function normalize_3d_ts(x: number, y: number, z: number): [number, number, number] {
  const length = Math.sqrt(x * x + y * y + z * z);
  if (length === 0) {
    return [0.0, 0.0, 0.0];
  }
  return [x / length, y / length, z / length];
}
