// xylem:job xylem:render.rgb_to_hsv
// xylem:function rgb_to_hsv_ts

// Python float floor-mod: the result takes the divisor's sign (h % 1.0 in Python).
function pyFloorMod(a: number, m: number): number {
  let r = a % m;
  if (r !== 0 && (r < 0) !== (m < 0)) {
    r += m;
  }
  return r;
}

export function rgb_to_hsv_ts(r: number, g: number, b: number): [number, number, number] {
  const high = Math.max(r, g, b);
  const low = Math.min(r, g, b);
  if (high === low) {
    return [0.0, 0.0, high];
  }
  const d = high - low;
  const s = d / high;
  let h;
  if (high === r) {
    h = pyFloorMod((g - b) / d, 6.0);
  } else if (high === g) {
    h = (b - r) / d + 2.0;
  } else {
    h = (r - g) / d + 4.0;
  }
  return [h / 6.0, s, high];
}
