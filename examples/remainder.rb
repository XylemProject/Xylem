# xylem:job xylem:math.remainder
# xylem:function remainder_rb

# math.remainder: IEEE 754 remainder, CPython's algorithm.
def xylem_remainder(x, y)
  absx = x.to_f.abs
  absy = y.to_f.abs
  m = absx % absy
  c = absy - m
  r = if m < c
        m
      elsif m > c
        -c
      else
        m - 2.0 * ((0.5 * (absx - m)) % absy)
      end
  x < 0 ? -r : r
end

def remainder_rb(x, y)
  return nil if !(x.finite? && y.finite?) || y == 0
  xylem_remainder(x, y)
end
