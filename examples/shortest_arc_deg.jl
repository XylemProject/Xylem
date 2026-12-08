# xylem:job xylem:math.shortest_arc_deg
# xylem:function shortest_arc_deg_jl

function shortest_arc_deg_jl(a, b)
    d = mod(b - a, 360)
    if d > 180
        d -= 360
    end
    return d
end
