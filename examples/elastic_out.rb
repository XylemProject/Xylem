# xylem:job xylem:math.elastic_out
# xylem:function elastic_out_rb

# Python **: Integer ** negative Integer gives a Float (Ruby would give a Rational).
def xylem_pow(a, b)
  if a.is_a?(Integer) && b.is_a?(Integer)
    return a**b if b >= 0
    return a.to_f**b
  end
  a.to_f**b.to_f
end

def elastic_out_rb(t)
  return 0 if t == 0
  return 1 if t == 1
  xylem_pow(2, -10 * t) * xylem_pow(t * 10 - 0.75, 0.5) + 1
end
