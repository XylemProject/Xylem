# xylem:job xylem:math.cbrt_safe
# xylem:function cbrt_safe_rb

# Python **: Integer ** negative Integer gives a Float (Ruby would give a Rational).
def xylem_pow(a, b)
  if a.is_a?(Integer) && b.is_a?(Integer)
    return a**b if b >= 0
    return a.to_f**b
  end
  a.to_f**b.to_f
end

# math.copysign: magnitude of x with the sign of y, as a Float.
def xylem_copysign(x, y)
  m = x.to_f.abs
  y < 0 || (y.is_a?(Float) && y == 0 && (1.0 / y) < 0) ? -m : m
end

def cbrt_safe_rb(x)
  return nil unless x.finite?
  xylem_copysign(xylem_pow(x.abs, 1.0 / 3), x)
end
