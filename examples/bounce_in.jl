# xylem:job xylem:math.bounce_in
# xylem:function bounce_in_jl

_pypow(a::Integer, b::Integer) = b < 0 ? float(a)^b : a^b
_pypow(a, b) = a^b
_bounce_out(t) = t < 1 / 2.75 ? 7.5625 * t * t :
    t < 2 / 2.75 ? 7.5625 * _pypow(t - 1.5 / 2.75, 2) + 0.75 :
    t < 2.5 / 2.75 ? 7.5625 * _pypow(t - 2.25 / 2.75, 2) + 0.9375 :
    7.5625 * _pypow(t - 2.625 / 2.75, 2) + 0.984375
bounce_in_jl(t) = 1 - _bounce_out(1 - t)
