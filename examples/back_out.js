// xylem:job xylem:math.back_out
// xylem:function back_out_js

function back_out_js(t) {
  return 1 + (t - 1) ** 2 * (2.70158 * (t - 1) + 1.70158);
}

module.exports = { back_out_js };
