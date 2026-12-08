# xylem:job xylem:math.gain_safe
# xylem:function gain_safe_rb

# Python **: Integer ** negative Integer gives a Float (Ruby would give a Rational).
def xylem_pow(a, b)
  if a.is_a?(Integer) && b.is_a?(Integer)
    return a**b if b >= 0
    return a.to_f**b
  end
  a.to_f**b.to_f
end

def gain_safe_rb(x)
  return nil unless x.finite?
  x < 0.5 ? 0.5 * xylem_pow(2 * x, 0.5) : 1 - 0.5 * xylem_pow(2 * (1 - x), 0.5)
end
