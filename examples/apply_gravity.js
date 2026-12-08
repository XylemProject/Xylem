// xylem:job xylem:physics.apply_gravity
// xylem:function apply_gravity_js

function apply_gravity_js(velocity_y, gravity, dt) {
  return velocity_y + gravity * dt;
}

module.exports = { apply_gravity_js };
