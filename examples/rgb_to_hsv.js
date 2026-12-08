// xylem:job xylem:render.rgb_to_hsv
// xylem:function rgb_to_hsv_js

// Python float floor-mod: the result takes the divisor's sign (h % 1.0 in Python).
function pyFloorMod(a, m) {
  let r = a % m;
  if (r !== 0 && (r < 0) !== (m < 0)) {
    r += m;
  }
  return r;
}

function rgb_to_hsv_js(r, g, b) {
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

module.exports = { rgb_to_hsv_js };
