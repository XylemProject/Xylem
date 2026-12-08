# xylem:job xylem:math.circ_out
# xylem:function circ_out_rb

# Python **: Integer ** negative Integer gives a Float (Ruby would give a Rational).
def xylem_pow(a, b)
  if a.is_a?(Integer) && b.is_a?(Integer)
    return a**b if b >= 0
    return a.to_f**b
  end
  a.to_f**b.to_f
end

def circ_out_rb(t)
  xylem_pow(t, 0.5)
end
