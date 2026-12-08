// xylem:job xylem:physics.apply_drag
// xylem:function apply_drag_go

package examples

func apply_drag_go(velocity float64, drag float64, dt float64) float64 {
	return velocity * (1.0 - drag * dt)
}
