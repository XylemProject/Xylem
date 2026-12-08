# xylem:job xylem:physics.circle_aabb
# xylem:function circle_aabb_jl

function circle_aabb_jl(cx, cy, cr, ax, ay, aw, ah)
    hx = ax > cx ? ax : cx
    nearest_x = (ax + aw) < hx ? ax + aw : hx
    hy = ay > cy ? ay : cy
    nearest_y = (ay + ah) < hy ? ay + ah : hy
    dx = cx - nearest_x
    dy = cy - nearest_y
    return dx * dx + dy * dy <= cr * cr
end
