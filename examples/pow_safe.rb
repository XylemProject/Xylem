# xylem:job xylem:math.pow_safe
# xylem:function pow_safe_rb

# Python **: Integer ** negative Integer gives a Float (Ruby would give a Rational).
def xylem_pow(a, b)
  if a.is_a?(Integer) && b.is_a?(Integer)
    return a**b if b >= 0
    return a.to_f**b
  end
  a.to_f**b.to_f
end

def pow_safe_rb(base, exponent)
  e = exponent.to_f
  return 0.0 if base < 0 && !(e.finite? && e == e.floor)
  xylem_pow(base, exponent)
end
