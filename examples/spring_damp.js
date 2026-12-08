// xylem:job xylem:physics.spring_damp
// xylem:function spring_damp_js

function spring_damp_js(current, target, velocity, omega, dt) {
  const x = omega * dt;
  const decay = 1.0 / (1.0 + x + 0.48 * x * x + 0.235 * x * x * x);
  const change = current - target;
  const temp = (velocity + omega * change) * dt;
  const new_velocity = (velocity - omega * temp) * decay;
  const new_current = target + (change + temp) * decay;
  return [new_current, new_velocity];
}

module.exports = { spring_damp_js };
