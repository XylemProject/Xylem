// xylem:job xylem:math.sign_nonzero
// xylem:function sign_nonzero_js

function sign_nonzero_js(x) {
  return Number(x > 0) - Number(x < 0);
}

module.exports = { sign_nonzero_js };
