# xylem:job xylem:render.rgb_to_hsv
# xylem:function rgb_to_hsv_jl

function rgb_to_hsv_jl(r, g, b)
    high = r
    if g > high
        high = g
    end
    if b > high
        high = b
    end
    low = r
    if g < low
        low = g
    end
    if b < low
        low = b
    end
    if high == low
        return (0.0, 0.0, high)
    end
    d = high - low
    s = d / high
    if high == r
        h = mod((g - b) / d, 6.0)
    elseif high == g
        h = (b - r) / d + 2.0
    else
        h = (r - g) / d + 4.0
    end
    return (h / 6.0, s, high)
end
