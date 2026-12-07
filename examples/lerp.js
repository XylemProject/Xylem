// xylem:job xylem:math.lerp
// xylem:function lerp_js

function lerp_js(start, end, t) {
  return start + (end - start) * t;
}

module.exports = { lerp_js };
