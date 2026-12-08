// xylem:job xylem:math.expo_in
// xylem:function expo_in_js

function expo_in_js(t) {
  return t === 0 ? 0 : 2 ** (10 * (t - 1));
}

module.exports = { expo_in_js };
