// xylem:job xylem:math.abs_value
// xylem:function abs_value_js

function abs_value_js(value) {
  if (value < 0) return -value;
  return value;
}

module.exports = { abs_value_js };
