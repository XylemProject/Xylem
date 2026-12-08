# xylem:job xylem:physics.ray_circle
# xylem:function ray_circle_nim

import std/math

proc ray_circle_nim*(rx, ry, rdx, rdy, cx, cy, cr: float): float =
  let fx = rx - cx
  let fy = ry - cy
  let c = fx * fx + fy * fy - cr * cr
  if c <= 0.0:
    return 0.0
  let a = rdx * rdx + rdy * rdy
  if a == 0.0:
    return -1.0
  let b = fx * rdx + fy * rdy
  let disc = b * b - a * c
  if disc < 0.0:
    return -1.0
  let t = (-b - sqrt(disc)) / a
  if t < 0.0:
    return -1.0
  t
