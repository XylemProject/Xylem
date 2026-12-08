-- xylem:job xylem:math.shortest_arc_deg
-- xylem:function shortest_arc_deg_lua

function shortest_arc_deg_lua(a, b)
  local d = (b - a) % 360
  if d > 180 then
    d = d - 360
  end
  return d
end
