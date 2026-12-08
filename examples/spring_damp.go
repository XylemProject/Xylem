// xylem:job xylem:physics.spring_damp
// xylem:function spring_damp_go

package examples

func spring_damp_go(current, target, velocity, omega, dt float64) (float64, float64) {
	x := omega * dt
	decay := 1.0 / (1.0 + x + 0.48*x*x + 0.235*x*x*x)
	change := current - target
	temp := (velocity + omega*change) * dt
	newVelocity := (velocity - omega*temp) * decay
	newCurrent := target + (change+temp)*decay
	return newCurrent, newVelocity
}
