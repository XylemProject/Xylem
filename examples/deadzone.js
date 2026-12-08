// xylem:job xylem:math.deadzone
// xylem:function deadzone_js

function deadzone_js(value, threshold) {
  if (threshold < 0) threshold = -threshold;
  if (value < 0) {
    if (-value <= threshold) return 0;
    return value;
  }
  if (value <= threshold) return 0;
  return value;
}

module.exports = { deadzone_js };
