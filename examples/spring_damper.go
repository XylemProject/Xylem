// xylem:job xylem:physics.spring_damper
// xylem:function spring_damper_go

package examples

func spring_damper_go(current, target, velocity, k, damping, dt float64) (float64, float64) {
	accel := k*(target-current) - damping*velocity
	newVelocity := velocity + accel*dt
	newCurrent := current + newVelocity*dt
	return newCurrent, newVelocity
}
