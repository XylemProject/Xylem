# xylem:job xylem:math.shortest_arc_deg
# xylem:function shortest_arc_deg_rb

def shortest_arc_deg_rb(a, b)
  d = (b - a) % 360
  d -= 360 if d > 180
  d
end
