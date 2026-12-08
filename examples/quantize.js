// xylem:job xylem:math.quantize
// xylem:function quantize_js

function _pyfloordiv(a, b) {
  // Python float //, same steps as CPython float_floor_div.
  let mod = a % b;
  let div = (a - mod) / b;
  if (mod !== 0) {
    if ((b < 0) !== (mod < 0)) {
      mod += b;
      div -= 1.0;
    }
  }
  let floordiv;
  if (div !== 0) {
    floordiv = Math.floor(div);
    if (div - floordiv > 0.5) floordiv += 1.0;
  } else {
    const q = a / b;
    floordiv = (q < 0 || Object.is(q, -0)) ? -0 : 0;
  }
  return floordiv;
}

function quantize_js(x, step) {
  return _pyfloordiv(x / step, 1) * step;
}

module.exports = { quantize_js };
