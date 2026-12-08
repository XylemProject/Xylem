# xylem:job xylem:physics.spring_damp
# xylem:function spring_damp_ex

defmodule SpringDampEx do
  def spring_damp_ex(current, target, velocity, omega, dt) do
    x = omega * dt
    decay = 1.0 / (1.0 + x + 0.48 * x * x + 0.235 * x * x * x)
    change = current - target
    temp = (velocity + omega * change) * dt
    new_velocity = (velocity - omega * temp) * decay
    new_current = target + (change + temp) * decay
    {new_current, new_velocity}
  end
end
