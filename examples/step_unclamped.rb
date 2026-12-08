# xylem:job xylem:math.step_unclamped
# xylem:function step_unclamped_rb

def step_unclamped_rb(edge, x, width)
  return nil if width <= 0
  (x - edge).fdiv(width) + 0.5
end
