// xylem:job xylem:math.normalize_3d
// xylem:function normalize_3d_js

function normalize_3d_js(x, y, z) {
  const length = Math.sqrt(x * x + y * y + z * z);
  if (length === 0) {
    return [0.0, 0.0, 0.0];
  }
  return [x / length, y / length, z / length];
}

module.exports = { normalize_3d_js };
