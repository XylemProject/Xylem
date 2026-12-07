// xylem:job xylem:util.clamp
// xylem:function clamp_js

function clamp_js(value, minimum, maximum) {
  if (value < minimum) {
    return minimum;
  }
  if (value > maximum) {
    return maximum;
  }
  return value;
}

module.exports = { clamp_js };
