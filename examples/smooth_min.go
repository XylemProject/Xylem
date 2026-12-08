// xylem:job xylem:math.smooth_min
// xylem:function smooth_min_go

package examples

import "math"

func cFmax(a, b float64) float64 {
	if math.IsNaN(a) {
		return b
	}
	if math.IsNaN(b) {
		return a
	}
	if a > b {
		return a
	}
	return b
}

func cFmin(a, b float64) float64 {
	if math.IsNaN(a) {
		return b
	}
	if math.IsNaN(b) {
		return a
	}
	if a < b {
		return a
	}
	return b
}

func smooth_min_go(a float64, b float64, k float64) float64 {
	if (k <= 0.0) {
		return cFmin(a, b)
	}
	var h float64 = cFmax(k - math.Abs(a - b), 0.0) / k
	return cFmin(a, b) - h * h * k * 0.25
}
