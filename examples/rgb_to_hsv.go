// xylem:job xylem:render.rgb_to_hsv
// xylem:function rgb_to_hsv_go

package examples

import "math"

// rgbFloorMod is Python's float a % b (floor-mod: the result takes b's sign).
func rgbFloorMod(a, b float64) float64 {
	mod := math.Mod(a, b)
	if mod != 0 {
		if (b < 0) != (mod < 0) {
			mod += b
		}
	} else {
		mod = math.Copysign(0, b)
	}
	return mod
}

func rgb_to_hsv_go(r, g, b float64) (float64, float64, float64) {
	// Python max(r, g, b) / min(r, g, b): keep the earliest unless a later one is strictly bigger/smaller.
	high := r
	if g > high {
		high = g
	}
	if b > high {
		high = b
	}
	low := r
	if g < low {
		low = g
	}
	if b < low {
		low = b
	}
	if high == low {
		return 0.0, 0.0, high
	}
	d := high - low
	s := d / high
	var h float64
	if high == r {
		h = rgbFloorMod((g-b)/d, 6.0)
	} else if high == g {
		h = (b-r)/d + 2.0
	} else {
		h = (r-g)/d + 4.0
	}
	return h / 6.0, s, high
}
