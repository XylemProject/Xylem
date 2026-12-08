# xylem:job xylem:math.pulse
# xylem:function pulse_rb

def pulse_rb(x, low, high)
  low <= x && x <= high ? 1 : 0
end
