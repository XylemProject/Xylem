// xylem:job xylem:math.bias
// xylem:function bias_go

package examples

import "math"

func bias_go(x float64, bias float64) float64 {
	return math.Pow(x, math.Log(bias) / math.Log(0.5))
}
