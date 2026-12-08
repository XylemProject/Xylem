// xylem:job xylem:math.hermite
// xylem:function hermite_js

function hermite_js(t) {
  return t * t * (3 - 2 * t);
}

module.exports = { hermite_js };
