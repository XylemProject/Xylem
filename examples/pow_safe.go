// xylem:job xylem:math.pow_safe
// xylem:function pow_safe_go

package examples

import "math"

func pow_safe_go(base float64, exponent float64) float64 {
	if (base < 0.0 && exponent != math.Floor(exponent)) {
		return 0.0
	}
	return math.Pow(base, exponent)
}
