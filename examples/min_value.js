// xylem:job xylem:math.min_value
// xylem:function min_value_js

function min_value_js(left, right) {
  if (left < right) return left;
  return right;
}

module.exports = { min_value_js };
