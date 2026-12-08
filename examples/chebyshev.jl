# xylem:job xylem:math.chebyshev
# xylem:function chebyshev_jl

chebyshev_jl(x1, y1, x2, y2) = max(abs(x2 - x1), abs(y2 - y1))
