# xylem:job xylem:physics.apply_gravity
# xylem:function apply_gravity_nim

import std/math

proc apply_gravity_nim*(velocity_y, gravity, dt: float): float =
  velocity_y + gravity * dt
