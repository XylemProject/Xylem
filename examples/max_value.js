// xylem:job xylem:math.max_value
// xylem:function max_value_js

function max_value_js(left, right) {
  if (left > right) return left;
  return right;
}

module.exports = { max_value_js };
