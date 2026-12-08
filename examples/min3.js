// xylem:job xylem:math.min3
// xylem:function min3_js

function min3_js(x, y, z) {
  const m = x <= y ? x : y;
  return m <= z ? m : z;
}

module.exports = { min3_js };
