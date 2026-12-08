// xylem:job xylem:math.sine_in
// xylem:function sine_in_js

function sine_in_js(t) {
  return 1 - Math.cos(t * Math.PI / 2);
}

module.exports = { sine_in_js };
