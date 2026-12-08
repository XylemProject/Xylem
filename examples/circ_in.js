// xylem:job xylem:math.circ_in
// xylem:function circ_in_js

function circ_in_js(t) {
  return 1 - (1 - t) ** 0.5;
}

module.exports = { circ_in_js };
