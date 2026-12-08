// xylem:job xylem:math.mix_safe
// xylem:function mix_safe_js

function mix_safe_js(a, b, t) {
  if (!(Number.isFinite(a) && Number.isFinite(b) && Number.isFinite(t))) return null;
  return a + (b - a) * t;
}

module.exports = { mix_safe_js };
