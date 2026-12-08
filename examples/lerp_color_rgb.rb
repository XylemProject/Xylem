# xylem:job xylem:render.lerp_color_rgb
# xylem:function lerp_color_rgb_rb

def lerp_color_rgb_rb(r1, g1, b1, r2, g2, b2, t)
  [r1 + (r2 - r1) * t, g1 + (g2 - g1) * t, b1 + (b2 - b1) * t]
end
