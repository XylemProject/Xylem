// xylem:job xylem:physics.spring_damper
// xylem:function spring_damper_js

function spring_damper_js(current, target, velocity, k, damping, dt) {
  const accel = k * (target - current) - damping * velocity;
  const new_velocity = velocity + accel * dt;
  const new_current = current + new_velocity * dt;
  return [new_current, new_velocity];
}

module.exports = { spring_damper_js };
