-- xylem:job xylem:math.pingpong
-- xylem:function pingpong_lua

function pingpong_lua(x, length)
  return math.abs((x % (2 * length)) - length)
end
