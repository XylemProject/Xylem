// xylem:job xylem:math.max3
// xylem:function max3_js

function max3_js(x, y, z) {
  const m = x >= y ? x : y;
  return m >= z ? m : z;
}

module.exports = { max3_js };
