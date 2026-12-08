// xylem:job xylem:math.shortest_arc_deg
// xylem:function shortest_arc_deg_js

function _pymod(a, b) {
  // Python float %: the result takes the sign of the divisor.
  let m = a % b;
  if (m !== 0) {
    if ((b < 0) !== (m < 0)) m += b;
  } else {
    m = b < 0 ? -0 : 0;
  }
  return m;
}

function shortest_arc_deg_js(a, b) {
  let d = _pymod(b - a, 360);
  if (d > 180) d -= 360;
  return d;
}

module.exports = { shortest_arc_deg_js };
