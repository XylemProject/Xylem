// xylem:job xylem:math.noise1_safe
// xylem:function noise1_safe_go

package examples

import "math"

func noise1_safe_go(x float64) float64 {
	if math.IsInf(x, 0) || math.IsNaN(x) {
		return math.NaN()
	}
	i := math.Floor(x)
	f := x - i
	ii := int64(i)
	aRaw := (ii*1103515245 + 12345) & 0x7FFFFFFF
	bRaw := ((ii+1)*1103515245 + 12345) & 0x7FFFFFFF
	a := float64(aRaw) / float64(0x7FFFFFFF)
	b := float64(bRaw) / float64(0x7FFFFFFF)
	u := f * f * (3.0 - 2.0*f)
	return a + (b-a)*u
}
