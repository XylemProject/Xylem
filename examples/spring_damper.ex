# xylem:job xylem:physics.spring_damper
# xylem:function spring_damper_ex

defmodule SpringDamperEx do
  def spring_damper_ex(current, target, velocity, k, damping, dt) do
    accel = k * (target - current) - damping * velocity
    new_velocity = velocity + accel * dt
    new_current = current + new_velocity * dt
    {new_current, new_velocity}
  end
end
