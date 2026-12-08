// xylem:job xylem:math.expo_out
// xylem:function expo_out_js

function expo_out_js(t) {
  return t === 1 ? 1 : 1 - 2 ** (-10 * t);
}

module.exports = { expo_out_js };
