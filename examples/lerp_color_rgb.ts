// xylem:job xylem:render.lerp_color_rgb
// xylem:function lerp_color_rgb_ts

export function lerp_color_rgb_ts(r1: number, g1: number, b1: number, r2: number, g2: number, b2: number, t: number): [number, number, number] {
  return [r1 + (r2 - r1) * t, g1 + (g2 - g1) * t, b1 + (b2 - b1) * t];
}
