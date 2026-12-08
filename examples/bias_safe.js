// xylem:job xylem:math.bias_safe
// xylem:function bias_safe_js

function bias_safe_js(x, bias) {
  if (!(Number.isFinite(x) && Number.isFinite(bias))) return null;
  return x ** (Math.log(bias) / Math.log(0.5));
}

module.exports = { bias_safe_js };
