// xylem:job xylem:math.bias_safe
// xylem:function bias_safe_ts

export function bias_safe_ts(x: number, bias: number): number | null {
  if (!(Number.isFinite(x) && Number.isFinite(bias))) return null;
  return x ** (Math.log(bias) / Math.log(0.5));
}
