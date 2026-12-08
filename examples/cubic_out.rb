# xylem:job xylem:math.cubic_out
# xylem:function cubic_out_rb

# Python **: Integer ** negative Integer gives a Float (Ruby would give a Rational).
def xylem_pow(a, b)
  if a.is_a?(Integer) && b.is_a?(Integer)
    return a**b if b >= 0
    return a.to_f**b
  end
  a.to_f**b.to_f
end

def cubic_out_rb(t)
  1 - xylem_pow(1 - t, 3)
end
