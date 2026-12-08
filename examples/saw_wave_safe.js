// xylem:job xylem:math.saw_wave_safe
// xylem:function saw_wave_safe_js

function saw_wave_safe_js(x) {
  if (!(Number.isFinite(x))) return null;
  return x - Math.floor(x);
}

module.exports = { saw_wave_safe_js };
