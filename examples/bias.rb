# xylem:job xylem:math.bias
# xylem:function bias_rb

# Python **: Integer ** negative Integer gives a Float (Ruby would give a Rational).
def xylem_pow(a, b)
  if a.is_a?(Integer) && b.is_a?(Integer)
    return a**b if b >= 0
    return a.to_f**b
  end
  a.to_f**b.to_f
end

def bias_rb(x, bias)
  xylem_pow(x, Math.log(bias) / Math.log(0.5))
end
