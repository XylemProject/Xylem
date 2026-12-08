# xylem:job xylem:math.trunc
# xylem:function trunc_rb

# C fmod on floats: remainder with the sign of x.
def xylem_fmod(x, y)
  r = x.abs % y.abs
  x < 0 || (x == 0 && (1.0 / x) < 0) ? -r : r
end

# Python floor division (//): Integer#div for two integers, CPython's float algorithm otherwise.
def xylem_floordiv(a, b)
  return a.div(b) if a.is_a?(Integer) && b.is_a?(Integer)
  x = a.to_f
  y = b.to_f
  Kernel.raise ZeroDivisionError, "float floor division by zero" if y == 0.0
  mod = xylem_fmod(x, y)
  div = (x - mod) / y
  div -= 1.0 if mod != 0.0 && ((y < 0) != (mod < 0))
  return div if div.nan? || div.infinite?
  return((x / y) < 0 ? -0.0 : 0.0) if div == 0.0
  fl = div.floor.to_f
  fl += 1.0 if div - fl > 0.5
  fl
end

def trunc_rb(x)
  return nil unless x.finite?
  return xylem_floordiv(x, 1) if x >= 0
  -xylem_floordiv(-x, 1)
end
