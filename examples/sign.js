// xylem:job xylem:math.sign
// xylem:function sign_js

function sign_js(value) {
  if (value < 0) return -1;
  if (value > 0) return 1;
  return 0;
}

module.exports = { sign_js };
