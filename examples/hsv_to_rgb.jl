# xylem:job xylem:render.hsv_to_rgb
# xylem:function hsv_to_rgb_jl

function hsv_to_rgb_jl(h, s, v)
    if s == 0
        return (v, v, v)
    end
    h = mod(h, 1.0) * 6.0
    i = floor(h)
    f = h - i
    p = v * (1.0 - s)
    q = v * (1.0 - s * f)
    t = v * (1.0 - s * (1.0 - f))
    if i == 0
        return (v, t, p)
    end
    if i == 1
        return (q, v, p)
    end
    if i == 2
        return (p, v, t)
    end
    if i == 3
        return (p, q, v)
    end
    if i == 4
        return (t, p, v)
    end
    return (v, p, q)
end
