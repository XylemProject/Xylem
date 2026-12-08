// xylem:job xylem:math.next_power_of_two
// xylem:function next_power_of_two_js

function next_power_of_two_js(n) {
  let p = 1;
  while (p < n) {
    p *= 2;
  }
  return p;
}

module.exports = { next_power_of_two_js };
