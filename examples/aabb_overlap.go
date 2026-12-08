// xylem:job xylem:physics.aabb_overlap
// xylem:function aabb_overlap_go

package examples

func aabb_overlap_go(ax float64, ay float64, aw float64, ah float64, bx float64, by float64, bw float64, bh float64) bool {
	return (ax < bx + bw && ax + aw > bx && ay < by + bh && ay + ah > by)
}
