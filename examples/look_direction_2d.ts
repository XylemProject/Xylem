// xylem:job xylem:math.look_direction_2d
// xylem:function look_direction_2d_ts

export function look_direction_2d_ts(from_x: number, from_y: number, to_x: number, to_y: number): number {
  return Math.atan2(to_y - from_y, to_x - from_x);
}
