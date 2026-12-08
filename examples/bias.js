// xylem:job xylem:math.bias
// xylem:function bias_js

function bias_js(x, bias) {
  return x ** (Math.log(bias) / Math.log(0.5));
}

module.exports = { bias_js };
