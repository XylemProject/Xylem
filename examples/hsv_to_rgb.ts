// xylem:job xylem:render.hsv_to_rgb
// xylem:function hsv_to_rgb_ts

// Python float floor-mod: the result takes the divisor's sign (h % 1.0 in Python).
function pyFloorMod(a: number, m: number): number {
  let r = a % m;
  if (r !== 0 && (r < 0) !== (m < 0)) {
    r += m;
  }
  return r;
}

export function hsv_to_rgb_ts(h: number, s: number, v: number): [number, number, number] {
  if (s === 0) {
    return [v, v, v];
  }
  h = pyFloorMod(h, 1.0) * 6.0;
  const i = Math.floor(h);
  const f = h - i;
  const p = v * (1.0 - s);
  const q = v * (1.0 - s * f);
  const t = v * (1.0 - s * (1.0 - f));
  if (i === 0) {
    return [v, t, p];
  }
  if (i === 1) {
    return [q, v, p];
  }
  if (i === 2) {
    return [p, v, t];
  }
  if (i === 3) {
    return [p, q, v];
  }
  if (i === 4) {
    return [t, p, v];
  }
  return [v, p, q];
}
