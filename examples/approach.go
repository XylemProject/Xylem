// xylem:job xylem:math.approach
// xylem:function approach_go

package examples

func approach_go(current float64, target float64, step float64) float64 {
	if (step < 0.0) {
		step = -step
	}
	if (current < target) {
		var next_value float64 = current + step
		if (next_value > target) {
			return target
		}
		return next_value
	}
	{
		var next_value float64 = current - step
		if (next_value < target) {
			return target
		}
		return next_value
	}
}
