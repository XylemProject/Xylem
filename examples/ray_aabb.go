// xylem:job xylem:physics.ray_aabb
// xylem:function ray_aabb_go

package examples

import "math"

func ray_aabb_go(rx, ry, rdx, rdy, ax, ay, aw, ah float64) float64 {
	tMin := 0.0
	tMax := math.Inf(1)
	if rdx == 0 {
		if rx < ax || rx > ax+aw {
			return -1.0
		}
	} else {
		t1 := (ax - rx) / rdx
		t2 := (ax + aw - rx) / rdx
		if t1 > t2 {
			t1, t2 = t2, t1
		}
		if t1 > tMin {
			tMin = t1
		}
		if t2 < tMax {
			tMax = t2
		}
		if tMin > tMax {
			return -1.0
		}
	}
	if rdy == 0 {
		if ry < ay || ry > ay+ah {
			return -1.0
		}
	} else {
		t1 := (ay - ry) / rdy
		t2 := (ay + ah - ry) / rdy
		if t1 > t2 {
			t1, t2 = t2, t1
		}
		if t1 > tMin {
			tMin = t1
		}
		if t2 < tMax {
			tMax = t2
		}
		if tMin > tMax {
			return -1.0
		}
	}
	return tMin
}
