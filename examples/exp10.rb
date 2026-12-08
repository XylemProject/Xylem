# xylem:job xylem:math.exp10
# xylem:function exp10_rb

# Python **: Integer ** negative Integer gives a Float (Ruby would give a Rational).
def xylem_pow(a, b)
  if a.is_a?(Integer) && b.is_a?(Integer)
    return a**b if b >= 0
    return a.to_f**b
  end
  a.to_f**b.to_f
end

def exp10_rb(x)
  xylem_pow(10, x)
end
