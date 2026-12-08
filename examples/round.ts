// xylem:job xylem:math.round
// xylem:function round_ts

function _pyfloordiv(a: number, b: number): number {
  // Python float //, same steps as CPython float_floor_div.
  let mod = a % b;
  let div = (a - mod) / b;
  if (mod !== 0) {
    if ((b < 0) !== (mod < 0)) {
      mod += b;
      div -= 1.0;
    }
  }
  let floordiv: number;
  if (div !== 0) {
    floordiv = Math.floor(div);
    if (div - floordiv > 0.5) floordiv += 1.0;
  } else {
    const q = a / b;
    floordiv = (q < 0 || Object.is(q, -0)) ? -0 : 0;
  }
  return floordiv;
}

export function round_ts(x: number): number {
  return _pyfloordiv(x + 0.5, 1);
}
