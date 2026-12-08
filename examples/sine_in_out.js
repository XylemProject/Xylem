// xylem:job xylem:math.sine_in_out
// xylem:function sine_in_out_js

function sine_in_out_js(t) {
  return 0.5 * (1 - Math.cos(Math.PI * t));
}

module.exports = { sine_in_out_js };
