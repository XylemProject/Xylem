-- xylem:job xylem:math.inverse_lerp_unclamped
-- xylem:function inverse_lerp_unclamped_lua

function inverse_lerp_unclamped_lua(a, b, x)
  if a == b then
    return nil
  end
  return (x - a) / (b - a)
end
