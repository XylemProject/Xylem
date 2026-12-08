// xylem:job xylem:math.pow_safe
// xylem:function pow_safe_ts

export function pow_safe_ts(base: number, exponent: number): number {
  if (base < 0 && !Number.isInteger(exponent)) return 0.0;
  return base ** exponent;
}
