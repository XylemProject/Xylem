# xylem:job xylem:math.cubic_in_out
# xylem:function cubic_in_out_rb

# Python **: Integer ** negative Integer gives a Float (Ruby would give a Rational).
def xylem_pow(a, b)
  if a.is_a?(Integer) && b.is_a?(Integer)
    return a**b if b >= 0
    return a.to_f**b
  end
  a.to_f**b.to_f
end

def cubic_in_out_rb(t)
  t < 0.5 ? 4 * t * t * t : 1 - 4 * xylem_pow(1 - t, 3)
end
