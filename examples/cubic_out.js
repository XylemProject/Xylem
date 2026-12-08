// xylem:job xylem:math.cubic_out
// xylem:function cubic_out_js

function cubic_out_js(t) {
  return 1 - (1 - t) ** 3;
}

module.exports = { cubic_out_js };
