// xylem:job xylem:math.pow_safe
// xylem:function pow_safe_js

function pow_safe_js(base, exponent) {
  if (base < 0 && !Number.isInteger(exponent)) return 0.0;
  return base ** exponent;
}

module.exports = { pow_safe_js };
