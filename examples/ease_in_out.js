// xylem:job xylem:math.ease_in_out
// xylem:function ease_in_out_js

function ease_in_out_js(t) {
  return t < 0.5 ? 2 * t * t : -1 + (4 - 2 * t) * t;
}

module.exports = { ease_in_out_js };
