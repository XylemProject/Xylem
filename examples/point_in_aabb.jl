# xylem:job xylem:physics.point_in_aabb
# xylem:function point_in_aabb_jl

function point_in_aabb_jl(px, py, ax, ay, aw, ah)
    return ax <= px && px <= ax + aw && ay <= py && py <= ay + ah
end
