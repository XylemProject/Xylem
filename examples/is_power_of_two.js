// xylem:job xylem:math.is_power_of_two
// xylem:function is_power_of_two_js

function is_power_of_two_js(n) {
  return n > 0 && (n & (n - 1)) === 0;
}

module.exports = { is_power_of_two_js };
