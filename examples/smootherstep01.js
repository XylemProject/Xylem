// xylem:job xylem:math.smootherstep01
// xylem:function smootherstep01_js

function smootherstep01_js(t) {
  return t * t * t * (t * (t * 6 - 15) + 10);
}

module.exports = { smootherstep01_js };
