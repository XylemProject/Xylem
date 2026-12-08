// xylem:job xylem:math.quad_in_out
// xylem:function quad_in_out_js

function quad_in_out_js(t) {
  return t < 0.5 ? 2 * t * t : -1 + (4 - 2 * t) * t;
}

module.exports = { quad_in_out_js };
