# xylem:job xylem:math.noise1
# xylem:function noise1_rb

def noise1_rb(x)
  i = x.floor
  f = x - i
  a = ((i * 1103515245 + 12345) & 0x7FFFFFFF).fdiv(0x7FFFFFFF)
  b = (((i + 1) * 1103515245 + 12345) & 0x7FFFFFFF).fdiv(0x7FFFFFFF)
  u = f * f * (3 - 2 * f)
  a + (b - a) * u
end
