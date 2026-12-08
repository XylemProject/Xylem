// xylem:job xylem:math.mix
// xylem:function mix_js

function mix_js(a, b, t) {
  return a + (b - a) * t;
}

module.exports = { mix_js };
