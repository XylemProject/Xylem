# xylem:job xylem:math.rotate_vector_2d
# xylem:function rotate_vector_2d_rb

def rotate_vector_2d_rb(vx, vy, angle_radians)
  c = Math.cos(angle_radians)
  s = Math.sin(angle_radians)
  [vx * c - vy * s, vx * s + vy * c]
end
