// xylem:job xylem:math.exp2_safe
// xylem:function exp2_safe_js

function exp2_safe_js(x) {
  if (!(Number.isFinite(x))) return null;
  // math.pow raises OverflowError on overflow; the Python port returns None.
  const r = Math.pow(2.0, x);
  if (!Number.isFinite(r)) return null;
  return r;
}

module.exports = { exp2_safe_js };
