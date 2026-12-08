# xylem:job xylem:math.pingpong
# xylem:function pingpong_rb

def pingpong_rb(x, length)
  ((x % (2 * length)) - length).abs
end
