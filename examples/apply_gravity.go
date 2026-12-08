// xylem:job xylem:physics.apply_gravity
// xylem:function apply_gravity_go

package examples

func apply_gravity_go(velocity_y float64, gravity float64, dt float64) float64 {
	return velocity_y + gravity * dt
}
