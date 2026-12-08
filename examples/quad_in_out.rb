# xylem:job xylem:math.quad_in_out
# xylem:function quad_in_out_rb

def quad_in_out_rb(t)
  t < 0.5 ? 2 * t * t : -1 + (4 - 2 * t) * t
end
