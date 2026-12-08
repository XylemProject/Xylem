// xylem:job xylem:render.hsv_to_rgb
// xylem:function hsv_to_rgb_go

package examples

import "math"

// hsvFloorMod is Python's float a % b (floor-mod: the result takes b's sign).
func hsvFloorMod(a, b float64) float64 {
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

func hsv_to_rgb_go(h, s, v float64) (float64, float64, float64) {
	if s == 0 {
		return v, v, v
	}
	h = hsvFloorMod(h, 1.0) * 6.0
	i := math.Floor(h)
	f := h - i
	p := v * (1.0 - s)
	q := v * (1.0 - s*f)
	t := v * (1.0 - s*(1.0-f))
	if i == 0 {
		return v, t, p
	}
	if i == 1 {
		return q, v, p
	}
	if i == 2 {
		return p, v, t
	}
	if i == 3 {
		return p, q, v
	}
	if i == 4 {
		return t, p, v
	}
	return v, p, q
}
