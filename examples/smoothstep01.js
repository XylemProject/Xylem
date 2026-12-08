// xylem:job xylem:math.smoothstep01
// xylem:function smoothstep01_js

function smoothstep01_js(t) {
  return t * t * (3 - 2 * t);
}

module.exports = { smoothstep01_js };
