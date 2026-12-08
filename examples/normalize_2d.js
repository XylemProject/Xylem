// xylem:job xylem:math.normalize_2d
// xylem:function normalize_2d_js

function normalize_2d_js(x, y) {
  const length = Math.sqrt(x * x + y * y);
  if (length === 0) {
    return [0.0, 0.0];
  }
  return [x / length, y / length];
}

module.exports = { normalize_2d_js };
