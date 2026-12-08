// xylem:job xylem:math.fmod
// xylem:function fmod_js

function fmod_js(x, y) {
  if (!(Number.isFinite(x) && Number.isFinite(y)) || y === 0) return null;
  return x % y;
}

module.exports = { fmod_js };
