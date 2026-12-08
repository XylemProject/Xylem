// xylem:job xylem:math.exp10_safe
// xylem:function exp10_safe_js

function exp10_safe_js(x) {
  if (!(Number.isFinite(x))) return null;
  // math.pow raises OverflowError on overflow; the Python port returns None.
  const r = Math.pow(10.0, x);
  if (!Number.isFinite(r)) return null;
  return r;
}

module.exports = { exp10_safe_js };
