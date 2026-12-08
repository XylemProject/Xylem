// xylem:job xylem:math.diff
// xylem:function diff_js

function diff_js(x, y) {
  return x >= y ? x - y : y - x;
}

module.exports = { diff_js };
