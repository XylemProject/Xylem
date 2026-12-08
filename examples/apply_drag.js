// xylem:job xylem:physics.apply_drag
// xylem:function apply_drag_js

function apply_drag_js(velocity, drag, dt) {
  return velocity * (1 - drag * dt);
}

module.exports = { apply_drag_js };
