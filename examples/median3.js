// xylem:job xylem:math.median3
// xylem:function median3_js

function median3_js(x, y, z) {
  if (x > y) [x, y] = [y, x];
  if (y > z) [y, z] = [z, y];
  if (x > y) [x, y] = [y, x];
  return y;
}

module.exports = { median3_js };
