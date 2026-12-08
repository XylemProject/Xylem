// xylem:job xylem:math.bounce_out
// xylem:function bounce_out_js

function bounce_out_js(t) {
  return t < 1 / 2.75 ? 7.5625 * t * t : t < 2 / 2.75 ? 7.5625 * (t - 1.5 / 2.75) ** 2 + 0.75 : t < 2.5 / 2.75 ? 7.5625 * (t - 2.25 / 2.75) ** 2 + 0.9375 : 7.5625 * (t - 2.625 / 2.75) ** 2 + 0.984375;
}

module.exports = { bounce_out_js };
