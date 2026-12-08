// xylem:job xylem:math.sqrt_safe
// xylem:function sqrt_safe_js

function sqrt_safe_js(x) {
  if (x < 0) return null;
  return Math.sqrt(x);
}

module.exports = { sqrt_safe_js };
