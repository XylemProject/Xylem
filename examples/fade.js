// xylem:job xylem:math.fade
// xylem:function fade_js

function fade_js(t) {
  return t * t * t * (t * (t * 6 - 15) + 10);
}

module.exports = { fade_js };
