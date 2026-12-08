// xylem:job xylem:math.clamp_angle_safe
// xylem:function clamp_angle_safe_go

package examples

import "math"

func cIsFinite(x float64) bool {
	return !math.IsInf(x, 0) && !math.IsNaN(x)
}

func euclid_mod(x float64, period float64) float64 {
	var r float64 = math.Mod(x, period)
	if ((r < 0.0 && period > 0.0) || (r > 0.0 && period < 0.0)) {
		r += period
	}
	return r
}

func clamp_angle_safe_go(a float64, lo float64, hi float64) float64 {
	if (!cIsFinite(a) || !cIsFinite(lo) || !cIsFinite(hi)) {
		return math.NaN()
	}
	const turn = 360.0
	var span float64 = euclid_mod(hi - lo, turn)
	var off float64 = euclid_mod(a - lo, turn)
	if (off <= span) {
		return euclid_mod(lo + off, turn)
	}
	if (off - span <= turn - off) {
		return euclid_mod(hi, turn)
	}
	return euclid_mod(lo, turn)
}
