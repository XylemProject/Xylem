// xylem:job xylem:math.bias
// xylem:function bias_ts

export function bias_ts(x: number, bias: number): number {
  return x ** (Math.log(bias) / Math.log(0.5));
}
