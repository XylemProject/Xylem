// xylem:job xylem:math.sign_or_zero
// xylem:function sign_or_zero_js

function sign_or_zero_js(x) {
  return x < 0 ? -1 : x > 0 ? 1 : 0;
}

module.exports = { sign_or_zero_js };
